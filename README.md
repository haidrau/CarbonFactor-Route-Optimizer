# CarbonFactor-Route-Optimizer · 本土碳因子选择器
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> 帮「碳足迹 / 碳核查报告制作人员」回答一个问题：**我这份报告，排放因子该用哪个库、选对了没有？**

**快速导航**
- 我是碳核算 / 碳核查人员 → 看 [用 Skill（对话问答）](#用-skill对话问答)
- 我是开发者 / 要接进 AI 工作流 → 看 [用 MCP（程序调用）](#用-mcp程序调用)
- 我想补充因子库 / 改规则 / 写百科 → 看 [参与贡献](#参与贡献)

[English](#english) · [中文](#chinese)

---

<a name="chinese"></a>
## 中文

### 这是什么

**本土碳因子选择器**（CarbonFactor-Route-Optimizer）是一个**免费开源**的「中国本土因子库路由甄选 + 选库合理性检查」工具。它不帮你做碳核算，也不替你算排放，只解决核算之前最让人头疼的那一步：**排放因子到底该用哪一套？**

同一产品用不同库算出来的碳足迹结果能差一倍——仅「中国电网因子」一个数，四个来源就有四个值（中电联 0.6205 / CLCD 0.617 / GaBi 0.7611 / ecoinvent 0.962，最高差 55%）。一线从业者把这种状态总结为六个字：**「找不到、不好用、不敢用」**。

本项目的差异化：**中国本土因子 + 选库合理性检查**。现有开源的碳因子 MCP（carbon-factor-matcher、GreenCalculus 等）几乎全做欧美因子（ELCD / ecoinvent），没有中国本土库；而中文内容（数据库对比文章）是免费知识、不可执行。本项目补的正是中间这一格：既懂中国本土因子，又能给出能落地的选库建议，帮你把报告做到「审核通过」。

### 典型使用场景

对号入座，看你是不是正卡在下面这些事上：

| 你的角色 | 卡在哪 | 本项目怎么接 |
|---|---|---|
| 碳核查机构 / 报告编制人 | 同一产品换了三个库，结果差 50%，评审追问「为什么用这个库」 | 给选库理由 + 数据质量等级，把「选库依据」写进报告 |
| 企业 ESG / 出口碳足迹负责人 | 客户要 CBAM 或欧盟碳足迹，纠结用 ecoinvent 还是本土库 | 按「出口 / 国内」分流，告诉你中国部分怎么换本土因子 |
| 出口制造商（光伏、电池、铝材、钢铁） | 产品要过欧盟碳足迹，找不到中国本土产品因子 | 指出「重点工业库 4200+ 产品 → CPCD」的查证路径 |
| 咨询 / 第三方审核 | 甲方报告因子库用混了（GWP 版本、单位、时效） | 跑一遍合理性自检，列出 5 项检查点 |

一句话：**只要你的活里冒出「这份报告该用哪个排放因子库」，这个仓库就是给你准备的。** 如果你要的是自动算碳，或者已经定死 ecoinvent 一条路走到底，那它帮不上你。

### 能做什么 / 不能做什么（诚实边界）

| 能力 | 状态 |
|---|---|
| 列出因子库 + 元数据（授权、地域、行业、更新频率） | ✅ |
| 按规则推荐「库」+ 理由 + 数据质量等级 + 风险提示 | ✅ |
| 选库合理性检查（GWP 版本 / 单位 / 时效 / 混合库 / 替换比例） | ✅ |
| 返回「公开库」（国家库 / CPCD / 天工 / 省级清单）的因子数值 | ✅（注明来源） |
| 返回「商业库」（ecoinvent / CLCD / GaBi）的因子数值 | ❌ 只给「去哪查」 |
| 自动完成碳核算 / 生命周期建模 | ❌ 明确不做（那是 LCA 软件的事） |
| 保证「选对」 | ❌ 只给建议 + 风险提示，最终判断在人 |

### 多种使用形态（按你的工具选）

同一套能力（选库推荐 + 合理性检查）有三种使用方式，**按你用的工具或习惯选一种**：

| 你用的工具 / 偏好 | 用哪种 | 怎么接 |
|---|---|---|
| **WorkBuddy** | Skill（推荐） | 技能市场安装「碳足迹本土碳因子选择器」 |
| **Claude Code**（支持 SKILL.md） | Skill | 把 `skill/` 目录放进项目 / 用户 skills |
| **豆包 / Cursor / Claude Desktop / Cherry Studio 等** | MCP | 手工导入 `mcp/mcp.json`（改绝对路径） |
| **不想装任何环境、只要点选** | 在线向导（Web，开发中） | 浏览器打开即用，五步点选出结论 |

- **Skill** 是「给人用的对话问答」：碳核查人员用自然语言直接问「该用哪个库」，无需装任何环境。
- **MCP** 是「给程序 / Agent 用的标准接口」：适合接进**非 WorkBuddy / 非 SKILL.md 生态**的 AI 工作流（豆包等国内工作台主要走「导入 MCP」），程序化调用三个工具、拿到结构化返回。
- **在线向导** 是「零门槛的网页选择器」：不用装 Skill / MCP，浏览器打开逐题点选、直接出结论，适合完全不想装环境的用户。**开发中，上线后在本仓库给出入口链接。**

Skill 与 MCP 底层是**同一份静态资产**（`data/databases.csv` + `rules/rules.json` + `skill/references/`），**不连数据库、零部署成本、零版权风险**。在线向导与它们规则同源，作为独立 Web 应用另行部署。

### 用 Skill（对话问答）

把 `skill/` 目录作为 WorkBuddy Skill 加载，然后在对话里直接问：

- 「我做光伏组件的出口欧盟碳足迹，该用哪个因子库？」
- 「我要算一个再生铝锭的国内碳足迹，选什么库？」
- 「这份报告只用了 ecoinvent，选对了吗？」

Skill 会按五步决策树给出「推荐库 + 理由 + 数据质量等级 + 自检提醒」。详见 `skill/SKILL.md`。

### 用 MCP（程序调用）

```bash
pip install -r mcp/requirements.txt   # 等价于 pip install mcp
python mcp/server.py                  # stdio 模式（默认）
python mcp/server.py --http           # http 模式（可选，127.0.0.1:8000）
```

**三个工具**：

| 工具 | 功能 |
|---|---|
| `list_databases` | 列出因子库 + 元数据（按层级 / 授权过滤） |
| `recommend_factors` | 输入因子层级 / 用途 / 地理精度 / 产品 → 推荐库 + 理由 + 质量等级 |
| `check_selection` | 输入已用库清单 → 合理性检查结果 |

**手工导入各 AI 工具**：把 `mcp/mcp.json` 里的 `PATH/TO/...` 换成你 clone 后的绝对路径，粘进对应工具的 MCP 配置（WorkBuddy / Claude Desktop / Cursor / 豆包等，格式兼容 `mcpServers`）。

完整用法（工具参数、对话示例、各平台导入位置、不连库说明）见 **[`docs/mcp-usage.md`](docs/mcp-usage.md)**。

### 决策树（五步）

```
① 定因子层级：活动数据级（每单位能源/物料排放）→ 国家库第二版
              产品级（每单位产品碳足迹）→ 重点工业库 / CPCD
② 定用途：出口欧盟/CBAM → ecoinvent 为主 + 本土因子替换中国部分
          国内 → 本土库优先
③ 定地理精度：全国 / 省级 / 企业级
④ 定产品匹配：重点工业库(40 行业 4200+ 产品) → 中国全生命周期库 → CPCD → 行业均值兜底
⑤ 合理性自检：GWP 版本 / 单位 / 时效 / 混合铁律 / 替换比例
```

完整规则见 `rules/decision-tree.md`。

配套文档：
- 上手教程（五步选库一步步怎么走）：**[`docs/tutorial-选对因子库.md`](docs/tutorial-选对因子库.md)**
- 国内因子库官方链接导航：**[`docs/因子库导航.md`](docs/因子库导航.md)**

### 目录结构

```
CarbonFactor-Route-Optimizer/
├── README.md                    # 本文件（中英双语）
├── CONTRIBUTING.md              # 参与贡献指南（改元数据/规则/百科）
├── LICENSE                      # Apache-2.0（代码）+ CC-BY-4.0（数据/规则）
├── data/
│   └── databases.csv            # 因子库元数据表（15 库，机器可读）
├── rules/
│   ├── decision-tree.md         # 五步决策树（人读版）
│   └── rules.json               # 决策规则（机器读版）
├── mcp/
│   ├── server.py                # MCP 服务（3 工具，只读静态资产）
│   ├── mcp.json                 # 手工导入用的 MCP 配置模板
│   └── requirements.txt         # Python 依赖（mcp）
├── skill/                       # WorkBuddy Skill 源码
│   ├── SKILL.md
│   └── references/
│       ├── databases.md
│       └── rules.md
├── wiki/                        # 因子库百科（条目索引 + 模板）
│   └── README.md
└── docs/
    ├── mcp-usage.md             # MCP 使用指南（工具 + 对话用法 + 导入）
    ├── 因子库导航.md            # 国内因子库链接导航页（含 2026 新权威源）
    └── tutorial-选对因子库.md   # 教程
```

### 参与贡献

这个项目欢迎一切「让选库更准」的贡献，尤其是一线从业者的真实踩坑记录：

- 修正 / 新增因子库元数据（`data/databases.csv`）
- 完善决策规则（`rules/rules.json` + `rules/decision-tree.md`）
- 撰写某个因子库的百科条目（`wiki/`）

字段规范、合规红线、提交流程见 **[`CONTRIBUTING.md`](CONTRIBUTING.md)**。

### 合规说明

本项目**只开源「元数据 + 决策规则 + 引用指引」，不打包受版权保护的因子数值**。ecoinvent / CLCD / GaBi 等商业库只提供「去哪查」的引用指引；国家库 / CPCD / 天工 / 省级清单等公开库可引用数值（注明来源）。详见 `data/databases.csv` 的 `public_numeric` 字段。

### 免责声明

本项目只提供选库建议与合理性检查，**不替代主管部门审定、不出具核查报告、不背书任何第三方认证结论**。因子数值以各官方库最新发布为准。

### 许可

- 代码：Apache-2.0（见 `LICENSE`）
- 数据 / 规则 / 文档：CC-BY-4.0

---

<a name="english"></a>
## English

### What this is

**CarbonFactor-Route-Optimizer** ("Native Carbon Factor Selector") is a **free, open-source** toolkit for routing and selecting **China-native emission factor libraries**, with built-in rationality checks.

The same product's carbon footprint can differ by up to 100% depending on which library you use — for "China grid electricity factor" alone, four sources give four values (CEC 0.6205 / CLCD 0.617 / GaBi 0.7611 / ecoinvent 0.962). Practitioners sum it up as: **"can't find it, can't use it, daren't trust it."**

Our differentiator: **China-native factors + selection rationality checks.** Existing open-source carbon-factor MCPs (carbon-factor-matcher, GreenCalculus, etc.) cover almost exclusively Western factors (ELCD / ecoinvent). This project fills the gap in between — **native-factor-aware, executable, and auditable.**

### Typical use cases

See if any of these is you:

| Your role | The sticking point | How this project helps |
|---|---|---|
| Verification agency / report author | Same product, three libraries, 50% spread; reviewer asks "why this library?" | Gives selection rationale + data-quality grade so you can document the choice |
| Corporate ESG / export carbon-footprint lead | Client wants CBAM or EU PCF; torn between ecoinvent and China-native | Splits by export/domestic and shows how to swap in China-specific factors |
| Export manufacturer (PV, battery, aluminum, steel) | Needs China-native product factors for EU PCF | Points to the "National Industrial 4200+ products → CPCD" lookup path |
| Consulting / third-party audit | Client mixed libraries (GWP version, unit, timeliness) | Runs a rationality check with 5 checkpoints |

One line: **if "which emission-factor library should this report use?" ever comes up in your work, this repo is for you.** If you want automated carbon accounting, or you've already committed to ecoinvent end-to-end, it won't help.

### Honest capability boundary

| Capability | Status |
|---|---|
| List factor libraries + metadata (license / region / industry / update freq) | ✅ |
| Recommend a library + rationale + data-quality grade + risk flags | ✅ |
| Rationality check (GWP version / unit / timeliness / mixed libraries / substitution ratio) | ✅ |
| Return numeric factors for public libraries (national / CPCD / Tiangong / provincial) | ✅ (with source) |
| Return numeric factors for commercial libraries (ecoinvent / CLCD / GaBi) | ❌ points you to the source instead |
| Perform carbon accounting / LCA modeling | ❌ out of scope |
| Guarantee "the right pick" | ❌ recommendations + flags only; the human decides |

### Multiple ways to use (pick by your tool)

The same capability (library recommendation + rationality check) ships in three forms. Pick one by your tool or preference:

| Your tool / preference | Use | How |
|---|---|---|
| **WorkBuddy** | Skill (recommended) | Install "Carbon Footprint Native Factor Selector" from the skill marketplace |
| **Claude Code** (supports SKILL.md) | Skill | Put the `skill/` directory into your project / user skills |
| **Doubao / Cursor / Claude Desktop / Cherry Studio, etc.** | MCP | Hand-import `mcp/mcp.json` (edit the absolute path) |
| **No setup, just point-and-click** | Online wizard (Web, in development) | Open in browser, five steps, get a result |

- **Skill** is the conversational Q&A for humans: carbon practitioners ask "which library should I use?" in plain language, no environment setup.
- **MCP** is the standard interface for programs / agents: for AI workflows **outside the WorkBuddy / SKILL.md ecosystem** (domestic workbenches like Doubao primarily import MCP), calling three tools programmatically.
- **Online wizard** is the zero-friction web picker: no Skill/MCP install, click through the questions in the browser and get a result. **In development; a link will be posted here when live.**

Skill and MCP read the same static assets (`data/databases.csv` + `rules/rules.json` + `skill/references/`). **No database connection, zero deployment cost, zero licensing risk.** The online wizard uses the same rules but ships as a separate web app.

### Quick start (MCP)

```bash
pip install -r mcp/requirements.txt
python mcp/server.py          # stdio
python mcp/server.py --http   # http (optional)
```

| Tool | Purpose |
|---|---|
| `list_databases` | List factor libraries + metadata (filter by level / license) |
| `recommend_factors` | Given level / purpose / geo / product → recommended library + rationale + grade |
| `check_selection` | Given a list of libraries already used → rationality check result |

To hand-import into your AI tool, edit `mcp/mcp.json` (replace `PATH/TO/...` with your local absolute path) and paste into the tool's MCP config. Full usage (tool params, natural-language examples, per-platform import, "no database needed" rationale) is in **[`docs/mcp-usage.md`](docs/mcp-usage.md)**.

### Contribute

Corrections to library metadata (`data/databases.csv`), decision rules (`rules/rules.json`), and wiki entries (`wiki/`) are welcome — see **[`CONTRIBUTING.md`](CONTRIBUTING.md)**.

### License

- Code: Apache-2.0 (see `LICENSE`)
- Data / rules / docs: CC-BY-4.0

### Disclaimer

This project provides selection recommendations and rationality checks only. It does **not** replace official verification, does **not** issue verification reports, and does **not** endorse any third-party certification conclusion. Factor values are subject to each official library's latest release.
