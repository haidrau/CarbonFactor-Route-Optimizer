# MCP 使用指南

> 本土碳因子选择器（CarbonFactor-Route-Optimizer）的 MCP 服务：把「选对排放因子库」这个动作，接进任意 AI Agent / 编程工作流。

---

## 0. 什么时候用 MCP？（先确认你该用哪种）

本项目同一套能力（选库推荐 + 合理性检查）有两种接法，**先按你用的工具选一种**：

| 你用什么工具 | 该用哪种 | 说明 |
|---|---|---|
| **WorkBuddy** | **Skill**（推荐） | 技能市场装「碳足迹本土碳因子选择器」，自然语言直接问，体验最好 |
| **Claude Code**（支持 SKILL.md） | **Skill** | 把 `skill/` 目录放进 skills，无需装 Python |
| **豆包 / Cursor / Claude Desktop / Cherry Studio 等** | **MCP**（本指南） | 这些工具主要走「导入 MCP」，手工导入 `mcp/mcp.json` |

**一句话**：MCP 是给「非 WorkBuddy / 非 SKILL.md 生态」的工具用的标准接口。如果你在 WorkBuddy 或 Claude Code 里，优先用 Skill；如果你在豆包、Cursor、Claude Desktop 等其它工具里，用本指南的 MCP。

---

## 1. 这个 MCP 需要连数据库吗？—— 不需要

**零数据库、零后端、零网络、零部署成本。** 本 MCP 运行时只读仓库内的两份静态资产：

| 静态资产 | 内容 |
|---|---|
| `data/databases.csv` | 15 个因子库的元数据（授权 / 地域 / 行业 / 更新频率 / 官方链接） |
| `rules/rules.json` | 五步决策规则 + 合理性检查规则（机器可读） |

你在本地 `clone` 仓库、`pip install mcp` 之后即可直接运行，**不连接任何 PostgreSQL / 远程服务**，也不打包任何受版权保护的因子数值。这三点共同决定了它的合规边界与易用性：

1. **不连库** → 用户无需自建数据库，开箱即用；
2. **只读静态资产** → 规则和元数据是「引用指引」而非「商业数据」，可合法开源；
3. **不返回商业库数值** → ecoinvent / CLCD / GaBi 只给「去哪查」，规避版权风险。

> 说明：我们内部有一张 `carbon_factor` 数据表（用于**离线提炼规则**），但它是「生产原料」，不是「运行时依赖」。决策规则提炼完成后，运行时只依赖上面两份静态文件。你拿到的这个仓库，与那张表**完全解耦**。

---

## 2. 三个工具（tool）

MCP 暴露三个工具，覆盖「选库」这件事的三步：**列库 → 推荐 → 检查**。

### 2.1 `list_databases` —— 列出因子库 + 元数据

| 参数 | 取值 | 说明 |
|---|---|---|
| `factor_level` | `activity` / `product` / `any` | 因子层级：活动数据级 / 产品级 / 全部 |
| `license_type` | `public` / `commercial` / `any` | 授权：公开免费 / 商业付费 / 全部 |

**返回**：JSON 文本，含每个库的 `name_zh`、`developer`、`version`、`factor_level`、`license`、`public_numeric`（是否可公开引用数值）、`official_url`、`note`。

### 2.2 `recommend_factors` —— 推荐因子库 + 理由

| 参数 | 取值 | 说明 |
|---|---|---|
| `factor_level` | `activity` / `product` | 必填：活动数据级 / 产品级 |
| `purpose` | `export` / `domestic` | 必填：出口欧盟/CBAM / 国内 |
| `geo_precision` | `national` / `provincial` / `enterprise` | 可选，默认 `national` |
| `product` | 任意字符串 | 可选，如「光伏组件」「再生铝锭」 |

**返回**：文本，按五步决策树给出「推荐主库 + 理由 + 数据质量等级 + 自检提醒」。

### 2.3 `check_selection` —— 选库合理性检查

| 参数 | 取值 | 说明 |
|---|---|---|
| `libraries` | 字符串数组 | 已用库的 `name` 列表，如 `["ecoinvent", "national-ghg-factor-db-v2"]` |
| `notes` | 字符串 | 可选，补充说明（如「电力因子已替换为本土」） |

**返回**：文本，逐项检查 GWP 版本 / 单位 / 时效 / 混合库系统模型 / 替换比例，并给出降级提示。

---

## 3. 如何对话使用（自然语言示例）

在接入了本 MCP 的 AI 工具（豆包、Cursor、Claude Desktop、Cherry Studio 等）里，直接用自然语言提问，Agent 会自动路由到对应工具：

| 你说的话 | Agent 实际调用 |
|---|---|
| 「列出所有公开免费的产品级因子库」 | `list_databases(factor_level='product', license_type='public')` |
| 「我做光伏组件的出口欧盟碳足迹，该用哪个因子库？」 | `recommend_factors(factor_level='product', purpose='export', product='光伏组件')` |
| 「我要算一个再生铝锭的国内碳足迹，选什么库？」 | `recommend_factors(factor_level='product', purpose='domestic', product='再生铝锭')` |
| 「这份报告只用了 ecoinvent，选对了吗？」 | `check_selection(libraries=['ecoinvent'])` |
| 「我用了 ecoinvent，但把电力替换成本土因子了，帮我看下」 | `check_selection(libraries=['ecoinvent','national-ghg-factor-db-v2'], notes='电力已替换为本土因子')` |

---

## 4. 如何手工导入（配置 json）

### 4.1 标准 stdio 配置

仓库根目录已提供 `mcp/mcp.json`，把 `PATH/TO/CarbonFactor-Route-Optimizer` 替换成你 clone 后的**绝对路径**即可：

```json
{
  "mcpServers": {
    "carbon-factor-selector": {
      "command": "python",
      "args": [
        "PATH/TO/CarbonFactor-Route-Optimizer/mcp/server.py"
      ]
    }
  }
}
```

- **Windows**：路径用正斜杠，例如 `"D:/code/CarbonFactor-Route-Optimizer/mcp/server.py"`；若 `python` 不在 PATH，把 `command` 改为你的 Python 绝对路径，如 `"D:/Python3/python.exe"`。
- **macOS / Linux**：`"command": "python3"`，路径如 `"/Users/you/CarbonFactor-Route-Optimizer/mcp/server.py"`。

### 4.2 各平台导入位置

| 平台 | 导入方式 |
|---|---|
| **WorkBuddy** | 编辑 `~/.workbuddy/mcp.json`，把上面的 `mcpServers` 合并进去，再到连接器管理页顶部「自定义连接器」里「信任」该服务 |
| **Claude Desktop** | Settings → Developer → Edit Config，粘贴进 `claude_desktop_config.json` 的 `mcpServers` |
| **Cursor** | Settings → MCP → Add new MCP server → 粘贴 JSON |
| **豆包 / Cherry Studio / Claude Code 等** | 各自的 MCP 配置页，格式均兼容 `mcpServers` |

### 4.3 运行方式

```bash
pip install -r mcp/requirements.txt   # 等价于 pip install mcp

python mcp/server.py          # stdio 模式（默认，MCP 客户端用这个）
python mcp/server.py --http   # HTTP(SSE) 模式，127.0.0.1:8000（可选，调试用）
```

---

## 5. 能力边界（诚实声明）

| 能力 | 状态 |
|---|---|
| 列出因子库 + 元数据（授权 / 地域 / 行业 / 更新频率） | ✅ |
| 按规则推荐「库」+ 理由 + 数据质量等级 + 风险提示 | ✅ |
| 选库合理性检查（GWP 版本 / 单位 / 时效 / 混合库 / 替换比例） | ✅ |
| 返回「公开库」（国家库 / CPCD / 天工 / 省级清单）的因子数值 | ✅（注明来源） |
| 返回「商业库」（ecoinvent / CLCD / GaBi）的因子数值 | ❌ 只给「去哪查」 |
| 自动完成碳核算 / 生命周期建模 | ❌ 明确不做 |
| 保证「选对」 | ❌ 只给建议 + 风险提示，最终判断在人 |

**免责**：本项目只提供选库建议与合理性检查，不替代主管部门审定、不出具核查报告、不背书任何第三方认证结论。
