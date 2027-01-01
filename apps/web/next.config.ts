import path from "node:path";
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  output: "standalone",
  async headers() {
    return ["/account", "/workspace", "/staff"].map((source) => ({
      source,
      headers: [
        { key: "Referrer-Policy", value: "no-referrer" },
        { key: "Cache-Control", value: "private, no-store" },
      ],
    }));
  },
  outputFileTracingRoot: path.resolve(__dirname, "../.."),
  // Keep repository instructions and dependency changes under project control.
  agentRules: false,
  experimental: {
    agentUpgrade: false,
  },
};

export default nextConfig;
