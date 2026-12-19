---
name: aleph-diagnostics
description: Runtime diagnostic server scaffolding, 6-level maturation, executable smoke contracts, and tmux agent health; supersedes interhelm skills and intermux:agents.
---

# Aleph Diagnostics (Compact)

Four modes (CUJ verification belongs to `Cujgel`):
1. **`scaffold` (default):** Discover existing `/diag/` routes first; bind loopback-only (`127.0.0.1`) `/diag/{health,ui/state,assert,diff,smoke-test}` and `/control/*` endpoints, record the server in `CLAUDE.md` (used by hooks), and verify live via [references/scaffold.md](references/scaffold.md).
2. **`mature` / `audit`:** Score current server/CLI maturity (6 levels: domain health → smoke tests → assert language → CLI formatting → diff engine → REPL+watch) via [references/maturation-ladder.md](references/maturation-ladder.md).
3. **`smoke`:** Define executable `POST /diag/smoke-test` contracts (`health`/`assert`/`ui_state`/`diff`) via [references/smoke-contracts.md](references/smoke-contracts.md).
4. **`agents`:** Call `intermux` MCP `list_agents` + `agent_health`; flag `stuck`, `crashed`, or same-directory conflicts.

Supersedes `interhelm:{runtime-diagnostics,diagnostic-maturation,smoke-test-design}` and `intermux:agents`.
