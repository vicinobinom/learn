#!/usr/bin/env bash
# Install and build the vendored Understand-Anything plugin.
# Needs Node.js >= 22 and pnpm >= 10.
set -euo pipefail
cd "$(dirname "$0")/../vendor/understand-anything-plugin"
CI=true pnpm install --frozen-lockfile
pnpm --filter @understand-anything/core build
node scripts/check-core-build.mjs
