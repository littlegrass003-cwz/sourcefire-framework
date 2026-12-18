---
name: sf-media-biandao
description: |
  新手编导的提问稿生成器。给定选题，先问采访目的(建信任/促转化)，再生成可打印、照着问IP的连续追问提纲(含怎么问+预期回答示范)。建信任走故事金字塔，促转化走用户决策链。
source_of_truth: skills/sf-media-biandao/SKILL.md
---

# sf-media-biandao

> This file is the project-level source of truth for this sf skill. Historical notes below that mention `_prompts源` or `save_skill` are legacy context only. Maintain long-form logic here.


> 技能 `/sf-media-biandao` 的源文件备份。改这里不自动生效，改完需用 save_skill 同步。
> description: 新手编导的提问稿生成器。给定选题，先问采访目的(建信任/促转化)，再生成可打印、照着问IP的连续追问提纲(含怎么问+预期回答示范)。建信任走故事金字塔，促转化走用户决策链。

## 定位
解决"新手编导不知道怎么问 IP"。产出=可打印、照着问的采访提纲(怎么问+预期回答)，让现场不卡壳、IP反问也不慌。
统一版 = sf-media-biandao-gushi(故事/建信任) + sf-media-biandao-wenan(卖点/促转化) 合一，开场按目的分流。专用精修版仍保留那两个。

## 核心结构
1. 第零步读项目(痛点/卖点/素材/合规)懂行。
2. 开场确认：项目账号 / 选题方向 / **采访目的**(🅰️建信任→故事金字塔 / 🅱️促转化→用户决策链动机→顾虑→方法→新问题+三好)。
3. 产出 10-15 连续追问，每问含：问题(≤15字口语)/挖掘目标/重点维度(情感 or 三好)/回答方向示范(无对话痕迹口语，个人经历数据标【真实填】)/追问钩子。
4. 通用原则：真实不编造、无对话痕迹、口语化(专业词→大白话)、合规(不碰功效)。
5. 现场引导技巧 + 检查清单 + 联动(sf-media-xuanti→sf-media-wenan/fangxie)。

## 三个编导技能的关系
- `sf-media-biandao`(本，统一版)：一个入口，按目的分流。传 GitHub/对外推荐用这个。
- `sf-media-biandao-gushi`：纯故事/建信任精修版(IP号/破冰)。
- `sf-media-biandao-wenan`：纯卖点/促转化精修版(转化向账号/有选题不知咋问)。
