# WorkBuddy Entry

This file is a thin WorkBuddy-side entry point. It holds no rules of its own.

**Read these first, in order:**

1. `AGENTS.md` — the universal front door and operating rules (highest priority).
2. `SOURCE_OF_TRUTH.md` — authority order + public/private boundary.
3. The relevant `skills/*/SKILL.md` before running any `sf-*` workflow.

WorkBuddy does not auto-load this file when you open the folder. Either start the session with:

> 先读 AGENTS.md，再按它说的做。

or wire that instruction into WorkBuddy's system prompt / config so it reads `AGENTS.md` on every run.

Everything a host needs is in `AGENTS.md`; this shim only points there so WorkBuddy lands on the same picture as every other host.

---

## 上架 WorkBuddy 开放平台（发布技能）

若要把这套系统发布到 WorkBuddy 开放平台（open.workbuddy.cn），**不要直接拿 `skills/` 打包**——平台有两条硬约束，本地真源不满足：

1. **frontmatter 必填 8 个字段**：`name` / `display_name` / `display_name_en` / `description` / `description_zh` / `description_en` / `version` / `author`。真源的 `SKILL.md` 只有 `name` + `description`。
2. **Skill 包仅支持两级目录**：`技能名/二级目录(references|scripts|templates)/文件`。`references/` 里只能放文件，**不能再套子文件夹**。

打包策略：整套系统（`sf` 路由器 + 31 个子技能）打成 **一个整包**，一次审核、一个头像、一个分类。子技能逻辑全部**拍平**进 `references/<技能名>.md`，`/sf` 分诊后读取对应文件执行（整包内无独立 `/sf-xxx` 命令）。

**生成整包：**

```bash
python3 tools/build-workbuddy-package.py
```

脚本从 `skills/` 真源自动生成 `dist/sf-content-system-workbuddy.zip`（真源一个字都不改，纯生成；`dist/` 已 gitignore）。改了任何技能后重跑即可。把产物上传到「发布管理 → 技能 → 发布技能 → 配置技能」，再补头像（512×512 JPG/PNG ≤500KB）、市场分类、服务类目，提交审核。
