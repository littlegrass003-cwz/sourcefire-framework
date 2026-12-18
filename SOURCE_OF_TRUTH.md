# Source of Truth

This workspace is the private SourceFire content operations workspace.

## Authority Order

When files conflict, use this order:

1. `SOURCE_OF_TRUTH.md` and `AGENTS.md`
2. `skills/*/SKILL.md`
3. Project files under `项目/sf-project/<project>/`
4. Global knowledge files under `知识库/`

Long-term skill logic is maintained only in `skills/*/SKILL.md`. The old `_prompts源/` prompt backups have been archived out of the tree (to git-ignored scratch) and are no longer authoritative.

## Private Assets

The following paths are private and must not be copied into a public repository:

- `项目/sf-project/`（all real projects — never copy any of them to public; gitignored）
- `知识库/reference/aidemeng/_source.xlsx`（original book spreadsheet — kept local; the derived Markdown template library IS public）
- Any real customer data, member data, live-stream transcripts, business model files, pricing strategy, private testimonials, or published drafts tied to real clients.

Note: the `aidemeng` Markdown template library (索引.md + 人设/流量/涨粉/变现.md) is a de-identified 361-template structure library and IS cleared for the public framework. Only the raw `_source.xlsx` stays private.

## Public Framework Boundary

The public framework may contain only:

- System structure and workflow documentation
- Empty project templates
- Demo projects with fake names and fake data
- Sanitized `sf-*` skill instructions
- Generic knowledge-card templates

The public framework must not contain any real project/client/person name, real pricing, real business strategy, real account data, or real customer evidence.

## Maintenance Rule

This workspace (`sourcefire-framework`, formerly `ai.thought`) is both the working copy and the open-source repo. The public repo is **`sourcefire-framework`**.

Privacy is enforced by `.gitignore`, not by a separate folder:

- `.gitignore` excludes all real projects (`项目/sf-project/`), local tool data (`.obsidian/`, `.workbuddy/`, `.agents/`, `.sf/`), scratch (`tmp/`), and raw private assets (`*.xlsx`, `*.docx`).
- Only the framework itself ships publicly: `skills/`, de-identified `知识库/`, the empty `项目/_项目模板/`, and the entry/doc files.
- **Before every push, run `git status` and confirm the staged file list contains no real project or private data.** The skills, knowledge cards, templates, and docs have already been de-identified (no real client names).
