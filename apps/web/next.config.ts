import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  transpilePackages: ["@ledgerbridge/shared-types", "@ledgerbridge/ui"],
};

export default nextConfig;
