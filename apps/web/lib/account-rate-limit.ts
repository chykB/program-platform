import { createHmac } from "node:crypto";
import type { Pool, PoolClient } from "pg";

const windowMs = 900_000;
const rules = {
  signIn: [30, 5],
  delivery: [20, 3],
  redeem: [20, 3],
} as const;

export async function transaction<T>(database: Pool, work: (client: PoolClient) => Promise<T>) {
  const client = await database.connect();
  try {
    await client.query("BEGIN");
    const result = await work(client);
    await client.query("COMMIT");
    return result;
  } catch (error) {
    await client.query("ROLLBACK");
    throw error;
  } finally {
    client.release();
  }
}

const reserveSql = `
  INSERT INTO auth.rate_budget (key, expires_at, attempts) VALUES ($1, $2, 1)
  ON CONFLICT (key) DO UPDATE SET
    expires_at = CASE WHEN rate_budget.expires_at <= now() THEN excluded.expires_at ELSE rate_budget.expires_at END,
    attempts = CASE WHEN rate_budget.expires_at <= now() THEN 1 ELSE rate_budget.attempts + 1 END
  WHERE rate_budget.expires_at <= now() OR rate_budget.attempts < $3
  RETURNING expires_at
`;

export async function reserveAccountBudget(
  database: Pool,
  secret: string,
  operation: keyof typeof rules,
  identifier: string,
) {
  // Local-only routes share one trusted loopback source. Caller IP headers are ignored.
  const dimensions = ["source:loopback", "identifier:" + identifier];
  const keys = dimensions.map((dimension) =>
    createHmac("sha256", secret).update("account-rate:" + operation + ":" + dimension).digest("hex"));
  const expires = new Date(Date.now() + windowMs);

  // Sweep in a separate transaction to avoid acquiring expired-key locks after a source lock.
  await database.query("DELETE FROM auth.rate_budget WHERE expires_at <= now()");
  return transaction(database, async (client) => {
    const source = await client.query<{ expires_at: Date }>(reserveSql, [keys[0], expires, rules[operation][0]]);
    if (!source.rowCount) return null;
    const target = await client.query<{ expires_at: Date }>(reserveSql, [keys[1], expires, rules[operation][1]]);
    if (!target.rowCount) return null;

    return async (inTransaction?: PoolClient) => {
      const release = async (refund: PoolClient) => {
        for (const [index, row] of [source.rows[0], target.rows[0]].entries()) {
          await refund.query(
            "UPDATE auth.rate_budget SET attempts=attempts-1 WHERE key=$1 AND expires_at=$2 AND attempts>0",
            [keys[index], row.expires_at],
          );
        }
      };
      if (inTransaction) await release(inTransaction);
      else await transaction(database, release);
    };
  });
}
