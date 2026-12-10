# Product Manager Skills

Product discovery, PRD review, and lightweight pre-PR review/visual E2E gating grounded in available project context and rules.

[中文说明](README.md)

## Included skills

- **[prd-discovery](skills/prd-discovery/SKILL.md)**: clarify intended outcomes, inspect relevant context, compare product approaches, and document current-to-target rule changes before drafting a PRD.
- **[prd-review](skills/prd-review/SKILL.md)**: review an existing PRD or prototype against available product rules and implementation evidence. Explain issues to product managers; keep technical evidence separate.
- **[pr-review](skills/pr-review/SKILL.md)**: run a fast, high-bar pre-PR gate before pushing or opening a PR: target-base/merge-tree check, changed-surface static/build/budget and cloud asset (COS/OSS/S3 + CDN) hygiene gates, dual-viewport real-browser visual E2E acceptance, fresh-context architectural & diff audit (blocking test tampering and unverified cross-repo guesses), Product-Intent Extraction + Engineer-Grade Rebuild (`NEEDS_REBUILD`) when architecture is damaged, and a concise conditional PR receipt (`READY` / `UNVERIFIED` / `BLOCKED` / `NEEDS_REBUILD`).

The skill instructions are primarily in Chinese. Ask your agent to respond in your preferred language. The workflows can be used separately and do not require a particular repository layout.

## Install

Codex CLI with plugin support:

```bash
codex plugin marketplace add jikefan/product-manager-skills
codex plugin add product-manager@jikefan-pm-skills
```

Claude Code:

```text
/plugin marketplace add jikefan/product-manager-skills
/plugin install product-manager@jikefan-pm-skills
```

Then ask your agent to use `prd-discovery`, `prd-review`, or `pr-review`. Claude Code also exposes `/product-manager:prd-discovery`, `/product-manager:prd-review`, and `/product-manager:pr-review`.

For Antigravity and other tools that support skill directories, copy `skills/prd-discovery/`, `skills/prd-review/`, and/or `skills/pr-review/` to your tool's skill location (such as `.agents/skills/`), retaining each directory's bundled resources. No plugin installation is required for that route.

### Optional `pstack` and `pixel-ui-qa` synergy (`pr-review`)

`pr-review` works standalone out of the box in Antigravity, Codex, and Claude Code using native isolated read-only subagents and browser tools. When installed locally, it automatically integrates with:

- **`pstack` / `agystack` (each tool gated individually)**: runs optional `deslop` before independent review (re-running affected checks if code changed), `blast-radius` for shared API/schema/state/config changes (falling back to caller search + caller tests), and `interrogate` for adversarial proof-based diff review (falling back to a fresh read-only subagent, or adversarial diff-only mode marked `UNVERIFIED` when nested subagents are disallowed).
- **`pixel-ui-qa` (or repo-local `*-pixel-ui-qa`)**: runs prototype structure extraction, DOM parity checks, and blind single-screen visual critique when a design or HTML prototype is present.

This GitHub marketplace is not a claim of listing in an official public plugin directory. Client support varies; use the standard skill-folder route when native plugins are unavailable.

## Context and boundaries

Provide your own product documentation, business rules, code or other authorized context. The skills follow applicable project guidance and do not require particular file names. Missing implementation evidence is marked as unknown, not invented.

Discovery is followed by independent PRD review, engineering design and implementation, and then pre-PR gating (`pr-review`) before opening a PR. Product teams decide desired behavior; engineering teams choose implementation. An accepted PRD is not a deployment or runtime-verification result, and `pr-review` uses four verdicts (`READY`, `UNVERIFIED`, `BLOCKED`, `NEEDS_REBUILD`): any check with a missing browser, offline baseline, isolated-review capability, or peer-repo verification must stay marked `UNVERIFIED`; unuploaded local media, conflicts, test tampering, or failed gates are `BLOCKED` with cited files/contracts; and broken architecture requires `NEEDS_REBUILD` to extract product polish and rebuild cleanly.

The package contains instructions and local development validators only. It has no hooks, telemetry, bundled MCP servers, background processes, or credential requirements. Data handling still depends on the AI host you use. Do not submit private project information in public issues.

## Development

```bash
python -m pip install -r requirements-dev.txt
python scripts/sync_manifests.py --check
python scripts/validate.py
python -m unittest discover -s tests -v
```

`plugin.json` is canonical. Run `python scripts/sync_manifests.py` after changing shared metadata. See [CONTRIBUTING.md](CONTRIBUTING.md) and [manual evaluation scenarios](evals/scenarios.md).

The automated checks validate packaging, not universal model quality. The scenarios are manual regression prompts, not claims of an independent benchmark.

## License

[MIT](LICENSE). Copyright 2026 jikefan. The skills are independently authored; references to other projects do not imply affiliation or bundled third-party code.
