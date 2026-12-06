# -*- coding: utf-8 -*-
"""
本土碳因子选择器 · MCP 服务
CarbonFactor-Route-Optimizer MCP server

三个工具（只读静态资产，不连数据库、不打包受版权因子数值）：
  1. list_databases   —— 列出因子库 + 元数据（按因子层级/地理/授权过滤）
  2. recommend_factors —— 输入因子层级/用途/地理精度/产品 → 推荐库 + 理由 + 质量等级
  3. check_selection  —— 输入已用库清单 → 合理性检查结果

依赖：pip install mcp

运行：
  python server.py            # stdio（默认）
  python server.py --http     # HTTP（可选，端口 8000）
"""

import csv
import json
import os
import sys

# 静态资产路径（相对本脚本上级目录）
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
DATABASES_CSV = os.path.join(_ROOT, "data", "databases.csv")
RULES_JSON = os.path.join(_ROOT, "rules", "rules.json")


def _load_databases():
    """读取因子库元数据表，返回 list[dict]。"""
    out = []
    with open(DATABASES_CSV, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            out.append(dict(row))
    return out


def _load_rules():
    with open(RULES_JSON, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# 工具实现
# ---------------------------------------------------------------------------

def _list_databases(factor_level=None, geo=None, license_type=None):
    """列出因子库元数据，支持过滤。"""
    dbs = _load_databases()
    result = []
    for d in dbs:
        if factor_level and factor_level != "any" and d.get("factor_level") != factor_level:
            continue
        if license_type and license_type != "any":
            lic = d.get("license", "")
            if license_type == "public":
                if "公开" not in lic and "免费" not in lic and "开源" not in lic:
                    continue
            elif license_type == "commercial":
                if "商业" not in lic and "付费" not in lic:
                    continue
        result.append({
            "id": d.get("name"),
            "name_zh": d.get("name_zh"),
            "developer": d.get("developer"),
            "version": d.get("version"),
            "factor_level": "活动数据级" if d.get("factor_level") == "activity" else "产品级",
            "license": d.get("license"),
            "public_numeric": d.get("public_numeric") == "是",
            "official_url": d.get("official_url"),
            "note": d.get("note"),
        })
    return result


def _recommend_factors(factor_level, purpose, geo_precision="national", product=None):
    """按规则推荐因子库。"""
    rules = _load_rules()
    level = "activity" if factor_level in ("activity", "活动数据级", "活动") else "product"

    lines = []
    # 第①步：因子层级
    if level == "activity":
        lines.append("【因子层级】活动数据级（每单位能源/物料排放）")
        lines.append(f"  首选：{rules['factor_levels']['activity']['primary_library']}")
        lines.append(f"  说明：{rules['factor_levels']['activity']['note']}")
    else:
        lines.append("【因子层级】产品级（每单位产品碳足迹）")
        lines.append(f"  首选：{rules['factor_levels']['product']['primary_library']}")
        lines.append(f"  备选：{', '.join(rules['factor_levels']['product']['fallback'])}")

    # 第②步：用途
    lines.append("")
    if purpose in ("export", "出口", "CBAM", "欧盟", "export_eu_cbam"):
        pr = rules["purpose_routing"]["export_eu_cbam"]
        lines.append("【用途】出口欧盟/CBAM/国际客户")
        lines.append(f"  策略：{pr['strategy']}")
        lines.append(f"  依据：{pr['evidence']}")
    else:
        pr = rules["purpose_routing"]["domestic"]
        lines.append("【用途】国内碳核查/绿色工厂/供应链")
        lines.append(f"  策略：{pr['strategy']}")
        lines.append(f"  推荐顺序：{' > '.join(pr['libraries'])}")

    # 第③步：地理精度
    lines.append("")
    geo_map = {
        "national": "全国级", "全国": "全国级",
        "provincial": "省级", "省": "省级",
        "enterprise": "企业级", "企业": "企业级",
    }
    geo_key = geo_map.get(geo_precision, geo_precision)
    if geo_key in ("全国级", "national"):
        libs = rules["geo_precision_routing"]["national"]
        lines.append(f"【地理精度】全国级 → 推荐：{' / '.join(libs)}")
    elif geo_key in ("省级", "provincial"):
        libs = rules["geo_precision_routing"]["provincial"]
        lines.append(f"【地理精度】省级 → 推荐：{' / '.join(libs)}")
        lines.append("  ⚠️ 中国全生命周期库 913/1007 条是全国级、缺省级细分，省级精度不要用它")
    else:
        lines.append("【地理精度】企业级 → 用企业实测数据（最高优先级，但非本工具提供）")

    # 第④步：产品匹配
    if product:
        lines.append("")
        lines.append(f"【产品匹配】产品「{product}」")
        lines.append(f"  查询顺序：{' → '.join(rules['product_match_priority'])}")
        lines.append(f"  兜底提示：{rules['product_match_fallback_note']}")

    # 第⑤步：自检提醒
    lines.append("")
    lines.append("【合理性自检（务必）】")
    for k, v in rules["check_rules"].items():
        lines.append(f"  - {v}")

    return "\n".join(lines)


def _check_selection(libraries, notes=""):
    """对已用库清单做合理性检查。"""
    rules = _load_rules()
    libs = [l.strip() for l in libraries if l and l.strip()]

    lines = ["【选库合理性检查】"]
    lines.append(f"已用库：{', '.join(libs) if libs else '(未提供)'}")
    lines.append("")

    # 检查 1：商业库混用（cut-off/APOS 无法从库名判断，但商业库+公开库混用要提示）
    commercial = [l for l in libs if "ecoinvent" in l or "clcd" in l.lower() or "gabi" in l.lower() or "sphera" in l.lower()]
    if commercial:
        lines.append("⚠️ 含商业库（ecoinvent/CLCD/GaBi）：若与公开库混用，须统一系统模型（cut-off 与 APOS 不混用）")

    # 检查 2：直接采用国际因子未校正（只用 ecoinvent/GaBi 而不用本土库）
    has_native = any(any(k in l for k in ("national", "key-industrial", "cpcd", "provincial", "zhejiang", "tiangong", "china-lca")) for l in libs)
    if libs and not has_native:
        lines.append("🔴 未使用任何中国本土库，仅用国际库：直接采用未校正国际因子 → 数据质量降至 1 分")

    # 检查 3：GWP 版本提示
    lines.append("⚠️ GWP 版本：AR2/AR4/AR5/AR6 不可混用（AR2 旧值甲烷21/N2O310，AR4 为25/298，AR5 为28/265）")

    # 检查 4：时效提示
    lines.append("⚠️ 时效：因子应 ≤3 年，使用 >5 年旧版库未分析 → 数据质量降至 2 分")

    # 检查 5：替换比例
    lines.append("⚠️ 替换比例：本土替换国际因子若 >30%，提示主库选错风险")

    # 检查 6：单位
    lines.append("⚠️ 单位：警惕「 KWh」带空格、tC/TJ 与 tC/GJ 差 1000 倍")

    if notes:
        lines.append("")
        lines.append(f"备注：{notes}")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# MCP 入口
# ---------------------------------------------------------------------------

def _build_mcp():
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError:
        print("缺少依赖 mcp，请先执行：pip install mcp", file=sys.stderr)
        sys.exit(1)

    mcp = FastMCP("carbon-factor-selector")

    @mcp.tool()
    def list_databases(factor_level: str = "any", license_type: str = "any") -> str:
        """列出因子库 + 元数据。

        参数：
          factor_level: 因子层级，'activity'(活动数据级) / 'product'(产品级) / 'any'(全部)
          license_type: 授权，'public'(公开免费) / 'commercial'(商业付费) / 'any'(全部)
        返回：因子库列表（JSON 文本）。
        """
        result = _list_databases(factor_level=factor_level, license_type=license_type)
        return json.dumps(result, ensure_ascii=False, indent=2)

    @mcp.tool()
    def recommend_factors(
        factor_level: str,
        purpose: str,
        geo_precision: str = "national",
        product: str = "",
    ) -> str:
        """按因子层级/用途/地理精度/产品推荐因子库。

        参数：
          factor_level: 'activity'(活动数据级) 或 'product'(产品级)
          purpose: 'export'(出口欧盟/CBAM) 或 'domestic'(国内)
          geo_precision: 'national'(全国) / 'provincial'(省级) / 'enterprise'(企业级)
          product: 具体产品名（可选，如「光伏组件」「再生铝锭」）
        返回：推荐库 + 理由 + 自检提醒（文本）。
        """
        return _recommend_factors(
            factor_level=factor_level,
            purpose=purpose,
            geo_precision=geo_precision,
            product=product or None,
        )

    @mcp.tool()
    def check_selection(libraries: list[str], notes: str = "") -> str:
        """对已用因子库清单做合理性检查。

        参数：
          libraries: 已用库的名称列表（如 ['ecoinvent', 'national-ghg-factor-db-v2']）
          notes: 补充说明（可选）
        返回：逐项检查结果与降级提示（文本）。
        """
        return _check_selection(libraries=libraries, notes=notes)

    return mcp


def main():
    http_mode = "--http" in sys.argv
    mcp = _build_mcp()
    if http_mode:
        # HTTP（SSE）模式，端口 8000
        mcp.run(transport="sse", host="127.0.0.1", port=8000)
    else:
        mcp.run()  # stdio


if __name__ == "__main__":
    main()
