#!/usr/bin/env bash
set -euo pipefail
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.codex/skills"
ln -sfn "$REPO_DIR" "$HOME/.agents/skills/sapphire-static-ad-factory"
ln -sfn "$REPO_DIR" "$HOME/.claude/skills/sapphire-static-ad-factory"
ln -sfn "$REPO_DIR" "$HOME/.codex/skills/sapphire-static-ad-factory"
echo "[✓] Installed sapphire-static-ad-factory into Claude Code, Codex & Agent Skills."
