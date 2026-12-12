# Vibe Vendor — Source & Attribution Ledger

Import batch: 2026-12-12  
Target branch: `curated-import-2026-12-12`  
Policy: curated reusable files only; original file contents are retained unchanged. Each source's original license is stored under `licenses/<source-id>/LICENSE`. The source path and destination path are recorded below.

> **Inventory reconciliation note (2026-12-13):** This file retains the historical 2026-12-12 import ledger above. Subsequent curated imports were appended in separate sections. The current machine-readable registration contains 66 unique paths in `registry.json`; the historical ledger and the current registry have not yet been fully reconciled item-by-item. Treat this as a documented inventory gap: a path listed in either record must be checked against the repository tree before assuming it is present or absent. New imports must update both records in the same change.

| Source repository | License | Imported source paths → destination paths |
|---|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT | `agents/security-auditor.md` → `agents/addyosmani-agent-skills/agents/security-auditor.md`; `agents/code-reviewer.md` → `agents/addyosmani-agent-skills/agents/code-reviewer.md`; `commands/review.toml` → `commands/addyosmani-agent-skills/commands/review.toml`; `commands/test.toml` → `commands/addyosmani-agent-skills/commands/test.toml`. |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | `skills/test-driven-development/SKILL.md`, `skills/writing-plans/SKILL.md`, `skills/verification-before-completion/SKILL.md` → matching paths under `skills/obra-superpowers/`. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | `skills/engineering/code-review/SKILL.md`, `skills/engineering/tdd/SKILL.md`, `skills/engineering/codebase-design/SKILL.md` → matching skill names under `skills/mattpocock-skills/`. |
| [wshobson/agents](https://github.com/wshobson/agents) | MIT | `plugins/backend-development/agents/{backend-architect,security-auditor,test-automator}.md` → `agents/wshobson-agents/`. |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | MIT | `categories/09-meta-orchestration/{multi-agent-coordinator,agent-organizer}.md` → `agents/voltagent-subagents/`. |
| [usestrix/strix](https://github.com/usestrix/strix) | Apache-2.0 | `skills/api-security-testing/SKILL.md`, `skills/owasp-top-10-testing/SKILL.md` → `skills/strix/`. |
| [upstash/context7](https://github.com/upstash/context7) | MIT | `packages/opencode/skills/context7-mcp/SKILL.md` → `mcps/context7/SKILL.md`. |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | MIT → Apache-2.0 transition notice in source LICENSE | `.claude/skills/issue-triage/SKILL.md` → `skills/modelcontextprotocol-servers/issue-triage/SKILL.md`. Source LICENSE retained verbatim. |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | MIT | `pkg/skills/catalog/skills/pull-request-code-review/SKILL.md`, `pkg/skills/catalog/skills/repository-health-review/SKILL.md` → `skills/github-mcp-server/`. |
| [feiskyer/claude-code-settings](https://github.com/feiskyer/claude-code-settings) | MIT | `settings/azure-foundry-settings.json`, `settings/openrouter-settings.json` → `settings/feiskyer-claude-code-settings/`; `agents/pr-reviewer.md` → `agents/feiskyer-claude-code-settings/`. API-key values remain placeholders as in source. |
| [karanb192/claude-code-hooks](https://github.com/karanb192/claude-code-hooks) | MIT | `plugins/block-dangerous-commands/.claude-plugin/plugin.json`, `plugins/block-dangerous-commands/hooks/hooks.json`, `plugins/block-dangerous-commands/block-dangerous-commands.js`, `plugins/block-dangerous-commands/README.md` → `hooks/karanb192-claude-code-hooks/block-dangerous-commands/`. |
| [shanraisshan/claude-code-hooks](https://github.com/shanraisshan/claude-code-hooks) | MIT | `.claude/hooks/config/hooks-config.json`, `.claude/hooks/scripts/hooks.py`, `.claude/hooks/HOOKS-README.md` → `hooks/shanraisshan-claude-code-hooks/`. |
| [google/adk-python](https://github.com/google/adk-python) | Apache-2.0 | `.agents/skills/adk-agent-builder/references/{multi-agent,parallel-and-fanout,human-in-the-loop}.md` → `loops/google-adk/`. |
| [ixartz/Next-js-Boilerplate](https://github.com/ixartz/Next-js-Boilerplate) | MIT | `src/templates/BaseTemplate.tsx`, `src/templates/BaseTemplate.test.tsx` → `templates/nextjs-boilerplate/`. |
| [t3-oss/create-t3-app](https://github.com/t3-oss/create-t3-app) | MIT | `cli/template/base/package.json`, `cli/template/base/next.config.js`, `cli/template/extras/config/_eslint.base.js` → `templates/create-t3-app/`. |
| [gvisor/gvisor](https://github.com/gvisor/gvisor) | Apache-2.0 | `examples/sandboxexec/python/safe_runner.py`, `examples/sandboxexec/python/README.md` → `sandboxes/gvisor/`. |
| [firecracker-microvm/firecracker](https://github.com/firecracker-microvm/firecracker) | Apache-2.0 | `docs/nitro-sandboxes/README.md` → `sandboxes/firecracker/nitro-sandboxes.md`. |
| [e2b-dev/E2B](https://github.com/e2b-dev/E2B) | Apache-2.0 | `packages/cli/README.md` → `sandboxes/e2b/cli-README.md`. |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Apache-2.0 | `README.md` → `mcps/playwright-mcp/README.md`. |
| [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | MIT | `src/skills.ts` → `mcps/firecrawl-mcp-server/skills.ts`. |
| [ccplugins/awesome-claude-code-plugins](https://github.com/ccplugins/awesome-claude-code-plugins) | Apache-2.0 | `plugins/agent-safety-preflight/.claude-plugin/plugin.json`, `plugins/agent-safety-preflight/commands/agent-preflight.md` → `plugins/ccplugins/agent-safety-preflight/`. |
| [centminmod/my-claude-code-setup](https://github.com/centminmod/my-claude-code-setup) | MIT | `.claude/agents/ux-design-expert.md` → `agents/centminmod-claude-setup/`; `.claude/commands/security/security-audit.md` → `commands/centminmod-claude-setup/`; `.claude/settings.json` → `settings/centminmod-claude-setup/`. |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | MIT | `.claude/agents/build-checker.md` → `agents/davila7-claude-code-templates/`; `.claude/commands/lint.md` → `commands/davila7-claude-code-templates/`. |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | MIT-style license; original retained | `docs/edge/en/learn/human-in-the-loop.mdx` → `loops/crewai/`; `docs/edge/en/concepts/agents.mdx` → `agents/crewai/`; `docs/edge/en/concepts/skills.mdx` → `skills/crewai/`. |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0; nested Discord LICENSE retained too | Discord plugin manifest, README, `skills/access/SKILL.md`, and `skills/configure/SKILL.md` → `plugins/anthropic-official/discord/`. |
| [fivetaku/gptaku_plugins](https://github.com/fivetaku/gptaku_plugins) | MIT | Core plugin manifest, README, hooks configuration, and setup skill → `plugins/gptaku/core/`. |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Apache-2.0 | `skills/graphify/SKILL.md` and its eight referenced guides under `graphify/skills/agents/references/` → `skills/graphify/graphify/`. |

## Exclusions and handling notes

- `21st-dev/magic-mcp` remains excluded under the earlier license rule; its ISC license did not meet the MIT/Apache-2.0 condition.
- `langchain-ai/langgraph` and `obra/superpowers-marketplace` were reviewed but no standalone, dependency-complete reusable file was selected in this batch.
- `mods/` remains reserved for future internal work.
- No project source files were edited. This is a curated file copy, not a GitHub Fork and not a complete mirror.
- Files with dependencies were selected only where their related reference files were also included, or where the source file is self-contained. A source file's presence does not imply that its original project dependencies have been installed or tested here.


## Additional runtime source import — 2026-12-13 (default branch: main)

The selected production runtime files for the four MCP servers were copied from the pinned upstream commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce` (2026-12-11). Every imported file carries its source path, pinned commit/date and applicable license in a leading comment or a format-safe provenance field. The original upstream transition license is retained at `licenses/modelcontextprotocol-servers/LICENSE`; package-level copies are also retained beside each runtime package.

### Filesystem runtime

- `src/filesystem/index.ts` → `mcps/reference-servers/runtime/src/filesystem/index.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/server.ts` → `mcps/reference-servers/runtime/src/filesystem/server.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/lib.ts` → `mcps/reference-servers/runtime/src/filesystem/lib.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/http.ts` → `mcps/reference-servers/runtime/src/filesystem/http.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/version.ts` → `mcps/reference-servers/runtime/src/filesystem/version.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/path-utils.ts` → `mcps/reference-servers/runtime/src/filesystem/path-utils.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/roots-utils.ts` → `mcps/reference-servers/runtime/src/filesystem/roots-utils.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/file-resources.ts` → `mcps/reference-servers/runtime/src/filesystem/file-resources.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/path-validation.ts` → `mcps/reference-servers/runtime/src/filesystem/path-validation.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/pinned-directory.ts` → `mcps/reference-servers/runtime/src/filesystem/pinned-directory.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/allowed-directories.ts` → `mcps/reference-servers/runtime/src/filesystem/allowed-directories.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/read-only-directories.ts` → `mcps/reference-servers/runtime/src/filesystem/read-only-directories.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/package.json` → `mcps/reference-servers/runtime/src/filesystem/package.json` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/filesystem/tsconfig.json` → `mcps/reference-servers/runtime/src/filesystem/tsconfig.json` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `LICENSE` → `mcps/reference-servers/runtime/src/filesystem/LICENSE` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT.

### Memory runtime

- `src/memory/index.ts` → `mcps/reference-servers/runtime/src/memory/index.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/memory/http.ts` → `mcps/reference-servers/runtime/src/memory/http.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/memory/version.ts` → `mcps/reference-servers/runtime/src/memory/version.ts` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/memory/package.json` → `mcps/reference-servers/runtime/src/memory/package.json` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `src/memory/tsconfig.json` → `mcps/reference-servers/runtime/src/memory/tsconfig.json` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `LICENSE` → `mcps/reference-servers/runtime/src/memory/LICENSE` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT.

### Git runtime

- `src/git/src/mcp_server_git/server.py` → `mcps/reference-servers/runtime/src/git/src/mcp_server_git/server.py` — MIT (declared by upstream package metadata).
- `src/git/src/mcp_server_git/__init__.py` → `mcps/reference-servers/runtime/src/git/src/mcp_server_git/__init__.py` — MIT (declared by upstream package metadata).
- `src/git/src/mcp_server_git/__main__.py` → `mcps/reference-servers/runtime/src/git/src/mcp_server_git/__main__.py` — MIT (declared by upstream package metadata).
- `src/git/src/mcp_server_git/transport.py` → `mcps/reference-servers/runtime/src/git/src/mcp_server_git/transport.py` — MIT (declared by upstream package metadata).
- `src/git/pyproject.toml` → `mcps/reference-servers/runtime/src/git/pyproject.toml` — MIT (declared by upstream package metadata).
- `src/git/uv.lock` → `mcps/reference-servers/runtime/src/git/uv.lock` — MIT (declared by upstream package metadata).
- `src/git/README.md` → `mcps/reference-servers/runtime/src/git/README.md` — CC-BY-4.0 (documentation).
- `LICENSE` → `mcps/reference-servers/runtime/src/git/LICENSE` — Upstream transition notice; original MIT contributions remain under MIT.

### Fetch runtime

- `src/fetch/src/mcp_server_fetch/server.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/server.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/title.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/title.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/mathml.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/mathml.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/memory.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/memory.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/pinning.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/pinning.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/timeout.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/timeout.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/simplify.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/simplify.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/__main__.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/__main__.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/__init__.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/__init__.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/allowlist.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/allowlist.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/transport.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/transport.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/concurrency.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/concurrency.py` — MIT (declared by upstream package metadata).
- `src/fetch/src/mcp_server_fetch/readability_js.py` → `mcps/reference-servers/runtime/src/fetch/src/mcp_server_fetch/readability_js.py` — MIT (declared by upstream package metadata).
- `src/fetch/pyproject.toml` → `mcps/reference-servers/runtime/src/fetch/pyproject.toml` — MIT (declared by upstream package metadata).
- `src/fetch/uv.lock` → `mcps/reference-servers/runtime/src/fetch/uv.lock` — MIT (declared by upstream package metadata).
- `src/fetch/README.md` → `mcps/reference-servers/runtime/src/fetch/README.md` — CC-BY-4.0 (documentation).
- `LICENSE` → `mcps/reference-servers/runtime/src/fetch/LICENSE` — Upstream transition notice; original MIT contributions remain under MIT.

### Shared runtime

- `tsconfig.json` → `mcps/reference-servers/runtime/tsconfig.json` — Apache-2.0 for new code; earlier unrelicensed contributions remain MIT per upstream LICENSE.
- `Authored in Vibe_vendor; documents upstream pinned runtime` → `mcps/reference-servers/runtime/BUILD_AND_LAUNCH.md` — Project-authored documentation.

Excluded from this runtime import: upstream tests, test fixtures, `node_modules`, `dist`, `.git`, Docker build artifacts, CI scripts, and all unrelated MCP servers. Runtime dependencies are represented by the selected package manifests and lockfiles. No package build or server execution was performed during transfer.
