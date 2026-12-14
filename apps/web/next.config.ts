import path from "node:path";
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  output: "standalone",
  outputFileTracingRoot: path.resolve(__dirname, "../.."),
  // Keep repository instructions and dependency changes under project control.
  agentRules: false,
  experimental: {
    agentUpgrade: false,
  },
};

export default nextConfig;
