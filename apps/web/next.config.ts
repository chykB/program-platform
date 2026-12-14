import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Keep repository instructions and dependency changes under project control.
  agentRules: false,
  experimental: {
    agentUpgrade: false,
  },
};

export default nextConfig;
