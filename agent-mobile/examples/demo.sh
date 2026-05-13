#!/usr/bin/env bash
set -euo pipefail

agent-mobile profile create lab --api http://localhost:8080
agent-mobile profile use lab
agent-mobile use --owner agent-1 --pool gads-main --provider gads --device ios-001
agent-mobile connection set --server-url http://YOUR-APPIUM-HUB:4723 --platform ios --udid 00008030-0018145A1A63402E
agent-mobile doctor
agent-mobile claim
agent-mobile snapshot
agent-mobile show @e3
agent-mobile tap @e3
agent-mobile release
