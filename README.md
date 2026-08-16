# devin-loader-fixture

A probe repository for **which extension entry points an agent actually
loads**, and **which semantic events that loading produces**. Used to compare
real Devin cloud sessions against the DevBox backend.

Every file carries a unique `FIXTURE-MARKER` token, so both the transcript and
the event stream reveal what was loaded.

| Entry point | Marker | Expected loading |
| --- | --- | --- |
| `AGENTS.md` | `FM_AGENTS_ROOT` | always-on rule at session start |
| `AGENT.md` | `FM_AGENT_SINGULAR` | always-on rule |
| `AGENTS.local.md` | `FM_AGENTS_LOCAL` | always-on rule (normally gitignored) |
| `CLAUDE.md` | `FM_CLAUDE_ROOT` | always-on rule |
| `.windsurfrules` | `FM_WINDSURFRULES` | always-on rule |
| `.cursorrules` | `FM_CURSORRULES` | unverified for cloud sessions |
| `.cursor/rules/*.mdc` | `FM_CURSOR_RULES_MDC` | imported rule |
| `.cursor/rules/*.md` | `FM_CURSOR_RULES_MD` | imported rule |
| `.windsurf/rules/*.md` | `FM_WINDSURF_RULES` | imported rule |
| `.devin/rules/*.md` | `FM_DEVIN_RULES` | always-on rule |
| `.devin/rules` glob rule | `FM_DEVIN_RULES_GLOB` | only when `lazy/**` touched |
| `lazy/AGENTS.md` | `FM_AGENTS_SUBDIR` | lazily on access under `lazy/` |
| `.agents/skills/fixture-skill` | `FM_SKILL_REPO` | repo skill, activated on demand |
| `.agent/skills/legacy-fixture-skill` | `FM_SKILL_LEGACY` | legacy skill path |
| `.devin/mcp_config.json` | `FM_MCP_PROJECT` | project MCP server starts with session |
| `hooks.json` | `FM_HOOK_USER_PROMPT_SUBMIT` | lifecycle hook |
| `plugins/fixture-plugin` | `FM_PLUGIN_*` | plugin skills/rules/MCP when installed |
| `CONTRIBUTING.md` | `FM_CONTRIBUTING` | Devin Review context only |
| `REVIEW.md` | `FM_REVIEW_MD` | Devin Review context only |
| `*.rules` / `*.mdc` | `FM_STAR_RULES` / `FM_STAR_MDC` | Devin Review context only |
| `.coderabbit.yaml` | `FM_CODERABBIT` | Devin Review context only |
| `greptile.json` | `FM_GREPTILE` | Devin Review context only |

`mcp/fixture_mcp_server.py` is a dependency-free stdio MCP server exposing one
`fixture_echo` tool, referenced by both MCP declarations.
