#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build-workbuddy-package.py
从 skills/ 真源自动生成 WorkBuddy 开放平台可上传的「SF 内容操盘系统」整包 zip。

为什么需要这个脚本（而不是直接拿 skills/ 打包）：
  WorkBuddy 开放平台（open.workbuddy.cn）发布技能有两条硬约束，本地真源不满足：
    1. frontmatter 必填 8 个字段：name / display_name / display_name_en /
       description / description_zh / description_en / version / author。
       我们的 skills/*/SKILL.md 只有 name + description，缺后 6 个。
    2. Skill 包仅支持「两级目录」：技能名/二级目录(references|scripts|templates)/文件。
       references/ 里只能放文件，不能再套子文件夹。
  另外整套系统是「一个 /sf 入口 + 31 个子技能」，上架时打成 **一个整包**最省事
  （1 次审核、1 个头像、1 个分类），而不是 32 个独立技能各审一次。

本脚本的做法（真源 skills/ 一个字都不改，纯生成）：
  - 以 skills/sf/SKILL.md 为路由器，补齐 8 必填 frontmatter，插入「自包含整包说明」，
    把「提示用户敲 /sf-xxx」改成「读取 references/sf-xxx.md 执行」。
  - 把其余 31 个子技能 **拍平** 进 references/：
      references/<技能名>.md              ← 该子技能的 SKILL.md 正文
      references/<技能名>-<附带文件>       ← 子技能自带的参考资料（如 interior 的 styles.md）
      scripts/<技能名>-<脚本文件>          ← 子技能自带的可执行脚本
  - 产物 zip 输出到 dist/（已 gitignore）。

用法：
    python3 tools/build-workbuddy-package.py
改了任何技能后，重跑本脚本即可得到最新整包。上传到
「开放平台 → 发布管理 → 技能 → 发布技能 → 配置技能」。
"""

import os
import re
import shutil
import sys

# ---- 路径：以本脚本所在位置推断仓库根（tools/ 的上一级）----
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SRC = os.path.join(REPO, "skills")
DIST = os.path.join(REPO, "dist")
BUILD = os.path.join(DIST, "_build")           # 临时装配目录
PKG = os.path.join(BUILD, "sf")
REF = os.path.join(PKG, "references")
SCR = os.path.join(PKG, "scripts")
ZIP_NAME = "sf-content-system-workbuddy.zip"

# ---- 路由器整包 frontmatter（WorkBuddy 8 必填字段齐全）----
ROUTER_FRONT = """---
name: sf
display_name: SF 内容操盘系统
display_name_en: SF Content Ops System
description: SF 内容操盘系统完整整包。不确定用哪个技能时用它——一句话说清你要干嘛，先分诊到领域(自媒体内容/私域成交/商业/设计/知识/项目)，再读取对应子技能执行。全系统32个技能自包含在一个技能里。
description_zh: SF 内容操盘系统完整整包：一个入口 /sf，内部两级分诊到32个子技能(选题/文案/剪辑/封面/发布/直播/拆解/私域成交/军师/品牌/设计/知识沉淀等)，把单个技能串成从引流到成交复盘的流水线。子技能逻辑全在 references/ 里。
description_en: The complete SF content-ops system in one skill. A single /sf entry triages your intent across 32 sub-skills (topics, scripts, editing, covers, publishing, private-domain closing, strategy, brand, design, knowledge) and chains them from traffic to conversion and review. All sub-skill logic is bundled inside the package.
version: 1.0.0
author: SourceFire
examples_zh:
  - "我想做条小红书，但不知道从哪开始"
  - "这周内容理一理，下一步该干嘛"
  - "第一次用这套系统，怎么用"
examples_en:
  - "I want to make a Xiaohongshu post but don't know where to start"
  - "Help me organize this week's content and what to do next"
  - "First time using this system, how does it work"
---
"""


def strip_front(txt):
    """去掉一个 YAML frontmatter 块。"""
    return re.sub(r"^---.*?---\n", "", txt, count=1, flags=re.S)


def get_desc(txt):
    m = re.search(r"^description:\s*(.+)$", txt, flags=re.M)
    return m.group(1).strip() if m else ""


def build():
    if not os.path.isdir(SRC):
        sys.exit(f"找不到 skills/ 目录：{SRC}")

    # 清理并新建装配目录
    if os.path.exists(BUILD):
        shutil.rmtree(BUILD)
    os.makedirs(REF)
    os.makedirs(SCR)

    subs = sorted(
        d for d in os.listdir(SRC)
        if os.path.isdir(os.path.join(SRC, d)) and d != "sf"
    )

    flat_notes = []
    for d in subs:
        sdir = os.path.join(SRC, d)

        # 收集除顶层 SKILL.md 外的附带文件
        extras = []
        for root, _, files in os.walk(sdir):
            for fn in files:
                rel = os.path.relpath(os.path.join(root, fn), sdir)
                if rel != "SKILL.md":
                    extras.append(rel)

        # 1. 先建「旧相对路径 -> 新拍平引用路径」映射，以及每个附带文件的落盘位置
        rename = {}       # 'references/styles.md' -> 'references/sf-design-interior-styles.md'
        destpath = {}     # 旧相对路径 -> 目标绝对路径
        for rel in sorted(extras):
            flat = f"{d}-{os.path.basename(rel)}"
            if rel.startswith("scripts/"):
                rename[rel] = f"scripts/{flat}"
                destpath[rel] = os.path.join(SCR, flat)
            else:
                rename[rel] = f"references/{flat}"
                destpath[rel] = os.path.join(REF, flat)
            flat_notes.append(f"{d}: {rel} -> {rename[rel]}")

        def apply_renames(text):
            # 把该技能内部对旧路径（含可能的 @ 前缀）的引用，统一改成拍平后的新路径。
            for old, new in rename.items():
                text = text.replace(old, new)
            for new in rename.values():
                text = text.replace("@" + new, new)
            return text

        # 2. 拷贝附带文件：文本文件改写其内部的互相引用，二进制直接拷
        for rel in sorted(extras):
            src_full = os.path.join(sdir, rel)
            try:
                with open(src_full, encoding="utf-8") as fh:
                    content = fh.read()
                with open(destpath[rel], "w", encoding="utf-8") as fh:
                    fh.write(apply_renames(content))
            except UnicodeDecodeError:
                shutil.copy(src_full, destpath[rel])

        # 3. 主 SKILL.md：去 frontmatter + 改写内部引用
        with open(os.path.join(sdir, "SKILL.md"), encoding="utf-8") as f:
            raw = f.read()
        desc = get_desc(raw)
        body = apply_renames(strip_front(raw))

        header = (
            f"# {d}\n\n> {desc}\n\n"
            f"> 【WorkBuddy整包】本文件是子技能 `{d}` 的完整逻辑。"
            f"被 /sf 分诊到此技能时严格按此执行。\n\n"
        )
        with open(os.path.join(REF, d + ".md"), "w", encoding="utf-8") as f:
            f.write(header + body.lstrip())

    # ---- 组装路由器 SKILL.md ----
    with open(os.path.join(SRC, "sf", "SKILL.md"), encoding="utf-8") as f:
        body = strip_front(f.read())

    sublist = " / ".join(subs)
    notice = f"""
---

## ⚠️ 本技能是自包含整包（WorkBuddy 版，务必先读）

整套 SF 系统的 **{len(subs)} 个子技能**逻辑都拍平放在本技能的 `references/` 目录下，每个子技能一个文件：`references/<技能名>.md`。

- 分诊到某个子技能后，**读取 `references/<技能名>.md` 并严格按它执行**（例如选题 → `references/sf-media-xuanti.md`）。
- 个别子技能有附带资料，也拍平在同目录，命名 `references/<技能名>-<文件名>`（如 `references/sf-design-interior-styles.md`）；可执行脚本在 `scripts/`。相关 .md 里已指好路径。
- **本整包里没有独立的 `/sf-xxx` 命令**——不要让用户去敲 `/sf-media-xuanti` 这类命令；全部通过读取对应 reference 文件来执行。下文路由表里的 `sf-media-xuanti`、`sf-siyu-jieda` 等名字，对应 `references/` 下的同名 `.md`。
- 若子技能要读 `项目/project/`、`知识库/` 等工作区资料而当前环境没有，按该子技能说明向用户索取必要信息，别编造。

> **子技能清单（{len(subs)} 个）：** {sublist}
"""

    anchor = '**你只负责"分诊+衔接"，具体创作/分析由被路由到的技能执行。**'
    if anchor in body:
        body = body.replace(anchor, anchor + "\n" + notice, 1)
    else:
        body = notice + "\n" + body

    body = body.replace(
        '选定后，告诉用户"这件事我用 **sf-xxx** 来做"，然后进入该技能流程（或提示用户 `/sf-xxx`）。',
        '选定后，告诉用户"这件事我用 **sf-xxx** 来做"，然后**读取 `references/<技能名>.md` 并按它执行**'
        '（不要提示用户敲 `/sf-xxx`，本整包无独立命令）。',
    )

    with open(os.path.join(PKG, "SKILL.md"), "w", encoding="utf-8") as f:
        f.write(ROUTER_FRONT + body)

    if not os.listdir(SCR):
        os.rmdir(SCR)

    # ---- 两级目录自检 ----
    too_deep = []
    for root, _, files in os.walk(PKG):
        rel = os.path.relpath(root, BUILD)        # 'sf' 或 'sf/references' ...
        depth = 0 if rel == "sf" else rel.count(os.sep)
        for fn in files:
            if depth + 1 > 2:
                too_deep.append(os.path.join(rel, fn))
    if too_deep:
        sys.exit("目录层级超限（WorkBuddy 仅支持两级）:\n  " + "\n  ".join(too_deep))

    # ---- 引用完整性自检 ----
    # 平台质检会扫每个 .md 里提到的 references|scripts|templates/文件，
    # 对不上真实文件就判「内置文件缺失」驳回。这里提前拦住，别生成会被驳回的包。
    # 只认「带扩展名」的路径（如 references/xxx.md），避免把句末的 references/. 这类
    # 普通语句误判为文件引用；并要求必须是真实文件（isfile），目录不算。
    ref_token = re.compile(r"(?:references|scripts|templates)/[A-Za-z0-9._-]+\.[A-Za-z0-9]+")
    scan_ext = (".md", ".yaml", ".yml", ".py", ".sh", ".txt")
    missing = []
    for root, _, files in os.walk(PKG):
        for fn in files:
            if not fn.endswith(scan_ext):
                continue
            try:
                with open(os.path.join(root, fn), encoding="utf-8") as fh:
                    text = fh.read()
            except UnicodeDecodeError:
                continue
            for tok in sorted(set(ref_token.findall(text))):
                if not os.path.isfile(os.path.join(PKG, tok)):
                    where = os.path.relpath(os.path.join(root, fn), PKG)
                    missing.append(f"{where} 引用了不存在的 {tok}")
    if missing:
        sys.exit(
            "引用完整性检查失败（平台会判「内置文件缺失」驳回）:\n  "
            + "\n  ".join(missing)
        )

    # ---- 打包（用 Python 内置 zipfile，跨平台、不依赖系统 zip）----
    import zipfile
    zip_path = os.path.join(DIST, ZIP_NAME)
    if os.path.exists(zip_path):
        os.remove(zip_path)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(PKG):
            for fn in sorted(files):
                full = os.path.join(root, fn)
                arc = os.path.relpath(full, BUILD)   # 'sf/...'
                zf.write(full, arc)
    # 收尾清理只是整洁，失败不影响已生成的 zip（best-effort）
    shutil.rmtree(BUILD, ignore_errors=True)

    size_kb = os.path.getsize(zip_path) / 1024
    print(f"✅ 生成整包：{os.path.relpath(zip_path, REPO)}")
    print(f"   子技能数：{len(subs)}  |  大小：{size_kb:.1f} KB（上限 3 MB）")
    if flat_notes:
        print("   拍平的附带文件：")
        for n in flat_notes:
            print("     " + n)
    print("   两级目录自检：通过")
    print("\n下一步：上传到 开放平台 → 发布管理 → 技能 → 发布技能 → 配置技能。")


if __name__ == "__main__":
    build()
