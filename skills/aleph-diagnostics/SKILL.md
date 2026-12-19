---
name: aleph-diagnostics
description: Unified runtime diagnostics, 6-level diagnostic server maturation, executable smoke-test contracts, and optional tmux agent health dashboard; supersedes interhelm:{runtime-diagnostics,diagnostic-maturation,smoke-test-design} and intermux:agents (CUJ verification delegates to Cujgel).
---

# Aleph Diagnostics — Runtime Diagnostic Servers, Smoke Contracts & Agent Health

Scaffold, mature, and verify structured HTTP diagnostic endpoints for native/daemon apps (Tauri, Electron, services where DevTools are unavailable), define executable smoke-test contracts, and inspect live tmux agent health.

> **CUJ boundary:** End-to-end Critical User Journey visual/semantic verification belongs to **`Cujgel`** (`cujgel:*`). Use `/diag/ui/state` here as a structured runtime surface underneath `Cujgel` or headless smoke contracts.

## Mode Selection

| Mode | Purpose | Lazy Reference |
|---|---|---|
| **`scaffold`** (default) | Scaffold `/diag/{health,diff,assert,smoke-test,ui/state}` & `/control/*` endpoints, templates, and `CLAUDE.md` registration | [references/scaffold.md](references/scaffold.md) |
| **`mature` / `audit`** | Assess diagnostic server maturity and advance across 6 levels (domain health → smoke tests → assert language → CLI formatting → diff engine → REPL+watch) | [references/maturation-ladder.md](references/maturation-ladder.md) |
| **`smoke`** | Author executable `POST /diag/smoke-test` contracts serving as the agreement between server and CLI client | [references/smoke-contracts.md](references/smoke-contracts.md) |
| **`agents`** (optional) | Live tmux agent session dashboard (`intermux` `list_agents` + `agent_health` MCP tools) | Inline steps below |

## Mode 1: `scaffold` (Runtime Diagnostic Endpoints & `CLAUDE.md` Registration)

Load [references/scaffold.md](references/scaffold.md) for the shipped templates, `/control/*` endpoints, implementation rules, and required `CLAUDE.md` registration (read by runtime hooks):
1. **Discover existing endpoints first:** Search `src/` / `src-tauri/` for `/diag/` or `health` before creating new routes; if a diagnostic server already exists, use it directly or switch to `mature`/`audit`.
2. **Core HTTP endpoints (loopback-only `127.0.0.1` by default — never expose unauthenticated `/diag/*` or `/control/*` on `0.0.0.0`):**
   - `GET /diag/health`, `GET /diag/ui/state`, `POST /diag/assert`, `POST /diag/diff`, `POST /diag/smoke-test`, plus optional `/control/*` action routes per [references/scaffold.md](references/scaffold.md).
3. **Register & verify live:** Record the diagnostic server in the project's `CLAUDE.md` (required for `interhelm` hooks) and verify structured JSON + failure behavior with `curl -sf`.

## Mode 2: `mature` & `audit` (6-Level Ladder)

Load [references/maturation-ladder.md](references/maturation-ladder.md). Default to **Audit mode** first to score current maturity before proposing the next level's CLI/server additions.

## Mode 3: `smoke` (Executable Smoke-Test Contracts)

Load [references/smoke-contracts.md](references/smoke-contracts.md) to define typed `health`, `assert`, `ui_state`, and `diff` checks that both the server and CLI client verify on every build.

## Mode 4: `agents` (Optional Tmux Agent Health via `intermux`)

When `intermux` MCP is loaded:
1. Call `list_agents` and `agent_health` to inspect all active tmux agent sessions.
2. Render a table (`Session | Status | CWD | Branch | Last Activity | Beads`) plus explicit warnings for `stuck` (>5m silent), `crashed`, or multiple agents editing the same directory.
3. For steering interactive CLI/tmux sessions, pair with `Zaka`/`Alwe` or `clavain:using-tmux-for-interactive-commands`.

## Legacy Compatibility

Supersedes `interhelm:runtime-diagnostics`, `interhelm:diagnostic-maturation`, `interhelm:smoke-test-design`, and `intermux:agents`. `interhelm:cuj-verification` is retired in favor of `Cujgel`.
