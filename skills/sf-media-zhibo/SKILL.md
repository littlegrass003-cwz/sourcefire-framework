---
name: sf-media-zhibo
description: |
  直播话术。为指定账号写一整场可照着念的直播口播——开场留人/建信任/产品讲解/互动憋单/逼单促单/留资返场全覆盖，自动读项目卖点价格人设+遵循项目口播规则、严守合规，附主播应对锦囊。带货+涨粉两用。
source_of_truth: skills/sf-media-zhibo/SKILL.md
---

# sf-media-zhibo

> This file is the project-level source of truth for this sf skill. Historical notes below that mention `_prompts源` or `save_skill` are legacy context only. Maintain long-form logic here.


> 技能 `/sf-media-zhibo` 的源文件备份。改这里不自动生效，改完需用 save_skill 同步。
> description: 直播话术。为指定账号写一整场可照着念的直播口播——开场留人/建信任/产品讲解/互动憋单/逼单促单/留资返场全覆盖，自动读项目卖点价格人设+遵循项目口播规则、严守合规，附主播应对锦囊。带货+涨粉两用。

## 核心结构
1. 第零步读项目：项目信息(痛点/卖点/价格/转化) + 人设 + 口播规则.md(优先) + 素材库 + 合规红线 + concepts(稀缺/社会认同/权威/锚定)。
2. 开场确认5件：项目账号 / 这场目的(带货/涨粉/两者) / 主推品+价格+优惠 / 时长 / 主播几人。
3. 六大模块口播(可裁剪，标【真实填】)：①开场留人 ②建信任人设 ③产品讲解(痛点→卖点→画面感) ④互动憋单(扣评论/社会认同/答疑) ⑤逼单促单(稀缺紧迫+价格锚定+行动指令) ⑥收尾留资返场。
4. 附主播应对锦囊：冷场/没人下单/负评/敏感问题合规回答。
5. 口语化大白话+用人设语气；合规(敏感行业不碰功效/绝对化词，证言标个人体验，优惠真实)。
6. 写入 `项目/sf-project/项目X/账号/<账号>/产出/`。

## 通用：不绑项目，项目专属说话方式走 `项目/sf-project/项目X/口播规则.md`。
