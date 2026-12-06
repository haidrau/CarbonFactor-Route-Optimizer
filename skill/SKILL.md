---
name: carbon-factor-selector
display_name: 碳足迹本土碳因子选择器
display_name_en: Carbon Footprint Native Factor Selector
version: 0.1.0
description: 帮碳足迹/碳核查报告制作人员一句话选对排放因子库，覆盖 15 大因子库。触发词：选因子库、该用哪个因子库、排放因子选库、碳足迹因子库、因子库路由、选库合理性检查。直接问「我做 XX 产品的出口/国内碳足迹该用哪个库」，即得推荐库 + 理由 + 质量等级 + 合理性检查。
description_zh: "别再翻来翻去找该用哪个排放因子库了。问一句「我做光伏组件的出口欧盟碳足迹，该用哪个库」，直接得到推荐库 + 理由 + 质量等级，还顺手帮你查选库有没有踩坑——GWP 版本、单位、时效、混合库、替换比例，一个不漏。AI 已注入中国本土因子库决策规则与元数据，覆盖 15 大因子库（国家温室气体因子库第二版、重点工业产品碳足迹数据库 2.0、CLCD、ecoinvent 等），选库这件事，从此一句话搞定。"
description_en: "Stop digging for the right factor library. Ask one question — 'which library for my PV module's EU carbon footprint?' — and get the recommended library, reasoning, and quality grade, plus a pitfall check (GWP version, unit, timeliness, mixed libraries, substitution ratio). Decision rules and China-native factor metadata are injected into the AI, covering 15 libraries (China GHG Factor Database v2, Key Industrial Product Carbon Footprint Database 2.0, CLCD, ecoinvent, and more)."
examples_zh:
  - "我做光伏组件的出口欧盟碳足迹，该用哪个因子库？"
  - "我要算一个再生铝锭的国内碳足迹，选什么库？"
  - "这份报告只用了 ecoinvent 的电力因子，选对了吗？"
examples_en:
  - "Which factor library should I use for an exported EU PV-module footprint?"
  - "What library should I pick for a domestic carbon footprint of recycled aluminum ingots?"
  - "My report only used ecoinvent electricity factors — is that correct?"
author: "天箭星科技"
---

# 碳足迹本土碳因子选择器

## 概述

本技能帮碳足迹 / 碳核查报告制作人员回答一个问题：**我这份报告，排放因子该用哪个库、选对了没有？**

它不帮你做碳核算，也不替你算排放，只解决核算之前的「选库」这个高频、后果严重的问题（同一产品用不同库结果能差一倍）。

## 核心能力

1. **选库推荐**：按「因子层级 × 用途 × 地理精度 × 产品属性 × 核算边界」推荐中国本土因子库 + 理由 + 数据质量等级；
2. **合理性检查**：对一份报告「已用哪些库、替换了哪些」做合规检查（GWP 版本 / 单位 / 时效 / 混合库 / 替换比例）；
3. **因子库导航**：提供中国本土 + 国际因子库的官方链接与授权说明。

## 五步决策流程

回答选库问题时，按下面五步走（详见 `references/rules.md`）：

1. **定因子层级**：活动数据级（每单位能源/物料排放）→ 国家温室气体排放因子数据库（第二版）；产品级（每单位产品碳足迹）→ 重点工业产品碳足迹数据库（2.0）→ CPCD → 中国全生命周期库。
2. **定用途**：出口欧盟/CBAM → ecoinvent 为主 + 本土因子替换中国部分；国内 → 本土库优先。
3. **定地理精度**：全国 / 省级 / 企业级。
4. **定产品匹配**：重点工业库（40 行业 4200+ 产品）→ 中国全生命周期库 → CPCD → 行业均值兜底（需标注）。
5. **合理性自检**：GWP 版本 / 单位 / 时效 / 混合铁律 / 替换比例。

## 使用方法

用户用自然语言描述核算场景，例如：

- 「我做光伏组件的出口欧盟碳足迹，该用哪个因子库？」
- 「我要算一个再生铝锭的国内碳足迹，选什么库？」
- 「这份报告用了 ecoinvent 的电力因子，选对了吗？」

回答时：
1. 先判断因子层级（活动数据级还是产品级）；
2. 再判断用途（出口还是国内）、地理精度、产品属性；
3. 给出推荐库 + 理由 + 数据质量等级；
4. 若用户给出「已用库清单」，做合理性检查并提示降级项。

## 因子库元数据

详见 `references/databases.md`（含两个 2026 新权威源：国家温室气体排放因子数据库第二版、重点工业产品碳足迹数据库 2.0）。

## 合规红线

1. **不得返回商业库的因子数值**（ecoinvent/CLCD/GaBi 只给「去哪查」）；
2. **不得打包受版权保护的因子数值**，公开库（国家库/CPCD/天工/省级清单）可引用数值但必须注明来源；
3. **不替代主管部门审定、不出具核查报告、不背书第三方认证结论**；
4. **不保证「选对」**——只给建议 + 风险提示，最终判断在人。

## 输出格式

选库建议输出应包含：
- 推荐主库 + 理由
- 备选/补充库 + 替换逻辑
- 数据质量等级（5★ 参照）
- 需人工确认的边界提示

合理性检查输出应包含：
- 逐项检查结果（GWP 版本 / 单位 / 时效 / 混合库 / 替换比例）
- 降级提示（对应扣分项）

## 相邻技能边界

- 本技能只做「选库 + 合理性检查」，**不做碳排放核算**。若诉求是碳排放核算与碳盘查，应转 `carbon-accounting`。
