type LocalAccountMail = {
  kind: "verify" | "reset" | "change-email" | "email-change-notice";
  to: string;
  link?: string;
  expiresAt: number;
};

const mailbox: LocalAccountMail[] = [];

export function deliverLocalAccountMail(message: LocalAccountMail) {
  if (!message.to.endsWith(".test")) throw new Error("Synthetic email address required.");
  const now = Date.now();
  while (mailbox.length && (mailbox.length >= 100 || mailbox[0].expiresAt <= now)) {
    mailbox.shift();
  }
  mailbox.push(message);
}

// In-process sink for local integration checks. No browser or network endpoint exposes it.
export function takeLocalAccountMail(to: string, kind: LocalAccountMail["kind"]) {
  const index = mailbox.findIndex((message) =>
    message.to === to && message.kind === kind && message.expiresAt > Date.now());
  return index < 0 ? undefined : mailbox.splice(index, 1)[0];
}
