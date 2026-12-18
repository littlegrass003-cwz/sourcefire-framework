# Agent Operating Rules

This is a private SourceFire content operations workspace. It contains real client projects and private business strategy.

## Universal Front Door (any host)

**This file is the single, host-neutral entry point.** Whatever AI tool is reading this folder — Claude, ChatGPT, Codex, Grok, or WorkBuddy — start here so every host ends up with the same picture. Per-host entry files are thin shims that all redirect back to this one:

| Host | Entry file it reads | Auto-loaded? |
| --- | --- | --- |
| Claude / Claude Code | `CLAUDE.md` → this file | Yes (auto-reads `CLAUDE.md`) |
| Codex (OpenAI) | `AGENTS.md` (this file) | Yes (auto-reads `AGENTS.md`) |
| Grok | `AGENTS.md` (this file) | **No** — open with: "先读 AGENTS.md，再按它说的做" |
| ChatGPT (consumer/app) | `CHATGPT.md` → this file | **No** — open with: "先读 AGENTS.md，再按它说的做" |
| WorkBuddy | `WORKBUDDY.md` → this file | **No** — same opener, or wire it into WorkBuddy's system prompt |

The source of truth for skill logic is always `skills/*/SKILL.md`. Distribution model: ship the real `skills/` folder with the workspace; every host (Claude, Codex, Grok, WorkBuddy) reads `skills/<name>/SKILL.md` natively — there is no intermediate pointer/bridge layer.

## Start Here

Before doing project work:

1. Read `SOURCE_OF_TRUTH.md`.
2. Identify the active project under `项目/sf-project/`, or start a new one with `/sf-core-info`.
3. Read the active project's `项目信息.md`, `合规红线.md`, `复盘.md`, account persona files, and relevant output indexes.
4. Read the relevant `skills/*/SKILL.md` before applying an `sf-*` workflow.

## Project Roles

- `项目/sf-project/<项目>/`: each real project (one folder per account/store/IP). **Private — gitignored, never shipped publicly.** Each holds its own 项目信息 / 口播规则 / 合规红线 / 复盘 and account files. Treat every real project as confidential; read that project's own `合规红线.md` for its specific compliance rules.
- `项目/_项目模板/`: the empty, reusable template (the only project-layer item that ships publicly). Copy it to start a new project.
- `知识库/`: global, de-identified knowledge base — neutral concept cards + reference libraries, open-sourceable.
- `skills/`: source of truth for all sf skills.
- `CLAUDE.md`, `CHATGPT.md`, `WORKBUDDY.md`: thin per-host entry shims that redirect to this file. No logic of their own.

## Public/Private Discipline

Never copy the following into public output:

- Any real project / client / account / person name, or internal brand strategy
- Real account data, member data, pricing, conversion paths, private WeChat/private-domain details
- Live-stream transcripts, true customer testimonials, unpublished drafts, strategic diagnosis files

When creating public materials, replace real projects with fake demo names and fake data.

## Knowledge Write Rule (prevents polluting the global knowledge base)

The global knowledge base (`知识库/concepts/`, `books/`, `reference/`) is **neutral, reusable ammunition — fully open-sourceable**. It must stay that way. Binding rules for any skill or action that writes into it:

1. **Global cards describe the source material only** (a book's / article's idea, mechanism, counter-intuitive point). They must **never** contain a real project name, account name, client name, brand name, price, or any project-specific landing detail.
2. **Direction is always global → project, never the reverse.** First distill a neutral global concept card. Then, if the user wants it applied to a specific business, generate a **project-specific** card and write it into `项目/sf-project/<项目>/知识库/` — never fold that landing content back into the global card.
3. The two-step is user-led: after writing the neutral card, **ask** whether to land it onto a specific project; only on confirmation write the project version. (See `skills/sf-know-zhishi/SKILL.md`.)
4. Global concept cards carry **no "可用于哪些项目" field**. Project fit lives in the project layer, not the global card.

Rationale: the global base is what gets open-sourced and shared; project bases are each business's private adaptation. Mixing project specifics into global cards is exactly what makes the framework leak private data and stop being reusable.

## Content Workflow

Use the `sf` workflow as the route:

- `sf-core-info`: core info collection — every project's starting point and the entry for updating project info whenever it changes
- `sf-media-loop`: manage content IDs, status cards, workflow bottlenecks, artifact paths, and review write-back routing
- `sf-media-xuanti`: generate topics with required counter-intuition
- `sf-media-xuanti-juzhen`: generate a track-level topic matrix (8 dimensions × 7 need-levels)
- `sf-media-biandao` / `-gushi` / `-wenan`: generate interview prompts (unified / story / selling-point)
- `sf-media-wenan-renshe`: write persona/story oral scripts
- `sf-media-wenan-richang`: write daily/product/knowledge oral scripts
- `sf-media-jianji`: create editing plans, timelines, subtitles, B-roll lists, and optional rough cuts from provided assets
- `sf-media-fengmian`: create cover titles, layouts, A/B cover concepts, image prompts, and optional cover images
- `sf-media-fabu`: create platform-ready publishing packages, pre-publish checks, archive plans, and review reminders
- `sf-media-zhibo`: write live-stream scripts
- `sf-media-xhs`: write Xiaohongshu posts
- `sf-media-chaijie`: analyze viral content without rewriting it
- `sf-media-fangxie`: analyze and rewrite based on a reference
- `sf-media-review`: record published content data, extract lessons, and feed results back into project memory
- `sf-siyu-jieda` / `-huashu` / `-fuma` / `-pyq` / `-sop` / `-fupan`: private-domain intake, closing scripts, repurchase/referral, moments copy, ops SOP, private-domain review
- `sf-biz-junshi`: business strategy diagnosis
- `sf-biz-brand`: brand core and expression (value proposition, slogan, culture wall)
- `sf-know-zhishi`: turn source material into knowledge cards
- `sf-design` / `-logo` / `-icon` / `-graphic` / `-interior`: design triage, brand logo, icon set, graphic/collateral, interior/3D

## Quality Rules

- Do not invent facts, data, testimonials, dates, prices, or claims.
- Obey the active project's `合规红线.md` for its赛道-specific rules. Common examples: health/food projects avoid medical efficacy claims (no treatment, cure, guaranteed results, absolute terms); training/finance projects avoid income/outcome guarantees. Each project's red lines differ — the project file is authoritative.
- Do not reuse materials a project has explicitly marked obsolete.
- Every new strategic conclusion should be written back to the relevant project file, snapshot, or decision record.

## Content Loop Hard Gate

The content loop is a closed loop, not a one-way pipeline. The following is binding and overrides any convenience shortcut:

1. **Nothing counts as "published" until it has passed through `sf-media-review`.** `sf-media-fabu` producing a publish package is not the end state.
2. **`sf-media-fabu` must write a pointer file** at `项目/sf-project/<project>/账号/<account>/产出/review_pending/<content-id>.md` (or project-level `产出/review_pending/` if the project has no account-level structure) every time it finalizes a publish. The pointer holds only: content ID, publish time, platform, and the path to the sf-media-loop status card. No data duplication.
3. **`sf-media-review` must delete the matching pointer** when it finishes data backfill and writes conclusions to project memory. It also pushes the sf-media-loop status card to `已闭环`. Pointerless publishes cannot be reviewed — refuse and tell the user to re-run `sf-media-fabu`.
4. **`sf-media-loop` must scan the active project/account `review_pending/` before issuing a new content ID or advancing the next piece.** If 3 or more pointers are stacked, block ID issuance and tell the user to clear the backlog via `sf-media-review` first. If 1–2 are stacked, warn but allow.

The purpose is to prevent the loop from degrading into write-only output. Every piece either reaches `已闭环` or blocks the next one.

## Future Maintenance

Long-form skill logic belongs in `skills/*/SKILL.md` — the single source of truth. Hosts read these files directly (copy `skills/*` into the host's skills directory, or open this workspace folder); there is no bridge/pointer layer to keep in sync.

The per-host entry shims (`CLAUDE.md`, `CHATGPT.md`, `WORKBUDDY.md`) and the host table under "Universal Front Door" are the cross-platform contract: any new host gets a 3-line shim that redirects here, never its own copy of the rules. Keep the host table in sync with the shims that exist.
