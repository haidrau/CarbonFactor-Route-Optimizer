# 因子库百科（Wiki）

> 这里是「本土碳因子选择器」的**因子库百科**：每个因子库的详细条目，供选库时查阅，也欢迎你参与修订。

## 一、条目索引

下表覆盖决策树用到的因子库（`data/databases.csv` 的 15 个）。「条目」列链接到每个库的详细说明页（`wiki/libraries/` 下，尚未创建的为待补充）。

| name | 中文名 | 层级 | 授权 | 条目状态 |
|---|---|---|---|---|
| `national-ghg-factor-db-v2` | 国家温室气体排放因子数据库（第二版） | 活动数据级 | 官方公开 | 待补充 |
| `key-industrial-pcf-db` | 重点工业产品碳足迹数据库（2.0） | 产品级 | 免费公益 | 待补充 |
| `cpcd` | CPCD 中国产品全生命周期温室气体排放系数库 | 产品级 | 公开 | 待补充 |
| `china-lca-factor-lib` | 中国全生命周期碳排放系数库 | 产品级 | 授权待确认 | 待补充 |
| `provincial-inventory` | 省级温室气体清单编制指南 | 活动数据级 | 公开 | 待补充 |
| `zhejiang-energy-db` | 浙江省能源品种数据库 | 活动数据级 | 公开 | 待补充 |
| `tiangong-lca` | 天工 LCA 数据库 | 产品级 | 开源免费 | 待补充 |
| `clcd` | CLCD 中国生命周期基础数据库 | 产品级 | 商业授权 | 待补充 |
| `ipcf` | 工业产品碳足迹平台（赛迪） | 产品级 | 商业/公益 | 待补充 |
| `ecoinvent` | ecoinvent 生命周期数据库 | 产品级 | 商业授权 | 待补充 |
| `gabi-sphera` | GaBi / Sphera LCA for Experts | 产品级 | 商业授权 | 待补充 |
| `agribalyse` | Agribalyse（法国 ADEME） | 产品级 | 免费 | 待补充 |
| `defra-greet-useeio` | DEFRA / GREET / USEEIO | 活动数据级 | 免费 | 待补充 |
| `ipcc-efdb-webfire-ember` | IPCC EFDB / EPA WebFIRE / Ember | 活动数据级 | 免费 | 待补充 |
| `iea-emissions` | IEA Emissions Factors | 活动数据级 | 付费订阅 | 待补充 |

## 二、条目模板

为某个库新建条目时，复制下面的模板到 `wiki/libraries/<name>.md` 并填写：

```markdown
# <库中文名>（<name>）

## 基本信息
- 发布 / 维护机构：
- 版本与发布时间：
- 官方入口：
- 授权类型：
- 更新频率：
- 数据规模：
- 因子层级：活动数据级 / 产品级

## 适用场景
- 适合：<什么报告 / 什么用途 / 什么行业>
- 不适合：<覆盖不到的场景>

## 覆盖边界
- 地理覆盖：
- 行业覆盖：
- 系统模型（cut-off / APOS）：

## 使用要点 / 踩坑记录
- <例如：913/1007 条为全国级、缺省级细分>
- <例如：GWP 采用 AR2 旧值>

## 与其它库的对比
- 相比 <某库>：<差异>

## 引用指引
- 数值可否公开引用：
- 引用时须标注的版本 / 年份：
```

## 三、如何参与

欢迎你补充或修订任何条目：Fork → 建条目 / 改内容 → 提 PR。字段规范与合规红线见 [CONTRIBUTING.md](../CONTRIBUTING.md)。**尤其欢迎「踩坑记录」**——你实际用某个库遇到过的坑，正是后来者最需要的。
