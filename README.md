# Sapphire Static Ad Factory

Personalized **Sapphire Lead Founder Edition** of the agent-driven static ad creative production pipeline — generating resumable batches of 100–150 reviewed DTC ad creatives with reference isolation, visual quality gates, and automated Meta/FTC supplement copy compliance checks.

## Upgrades in This Edition

- **Deterministic Ad Copy Compliance Gate (`tools/ad_compliance_gate.py`)**: Audits headline batches for mobile character-length limits (`<=65 chars`) and blocks Meta/Google supplement policy rejection triggers before burning image generation credits.
- **Unified Multi-Agent macOS Installer (`./install_macos.sh`)**: Links directly into Claude Code, Codex, and `~/.agents/skills`.
- **Resumable Batch Engine & Creative Standards**: Full prompt logging, reference isolation, and visual quality gates inherited from Sapphire Lead's production pipeline.

## Quickstart

```bash
git clone https://github.com/contactsalehinahmedpolin-collab/sapphire-static-ad-factory.git
cd sapphire-static-ad-factory
./install_macos.sh

# Audit static ad headlines before batch rendering
python3 tools/ad_compliance_gate.py "Clean daily formula that helps support steady focus"
```

## Attribution & License

MIT License © 2026 Salehin Ahmed Polin. Built on the MIT Sapphire Lead static ad pipeline (`karimzzy68-dotcom/static-design-automation`).
