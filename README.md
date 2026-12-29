# QuantDash Python Examples

<!-- profile-summary: 用 Python 查询多市场行情快照和复权 K 线 -->
<!-- 项目功能变更时，同步核对并更新上方的主页简介。 -->

[![PyPI](https://img.shields.io/pypi/v/quantdash?style=flat-square)](https://pypi.org/project/quantdash/)
[![Python](https://img.shields.io/pypi/pyversions/quantdash?style=flat-square)](https://pypi.org/project/quantdash/)
[![License: MIT](https://img.shields.io/badge/examples_license-MIT-yellow?style=flat-square)](LICENSE)
[![CI](https://github.com/quantdash-net/QuantDash/actions/workflows/ci.yml/badge.svg)](https://github.com/quantdash-net/QuantDash/actions/workflows/ci.yml)
[![Official Website](https://img.shields.io/badge/website-quantdash.net-blue?style=flat-square)](https://quantdash.net)
[![Documentation](https://img.shields.io/badge/docs-docs.quantdash.net-green?style=flat-square)](https://docs.quantdash.net)
[![Blog](https://img.shields.io/badge/blog-blog.quantdash.net-orange?style=flat-square)](https://blog.quantdash.net)

QuantDash 是面向开发者和量化研究员的多市场金融数据服务，提供 A 股、ETF、港股和美股行情数据。

本仓库是 QuantDash 官方 Python 示例与集成仓库，包含可运行示例、测试和后续开放的工作流；**不包含闭源 QuantDash SDK 的源代码**。SDK 通过 [PyPI](https://pypi.org/project/quantdash/) 分发，完整接口说明以[官方文档](https://docs.quantdash.net)为准。

> 请认准官方域名 `quantdash.net`、API 域名 `api.quantdash.net` 和 GitHub 账号 `quantdash-net`。

**已有 AKShare 脚本？** [在线体验 AKShare 迁移工具](https://quantdash-akshare.caiqing020824.chatgpt.site/?from=quantdash)，查看交互式报告、对比行情样本或生成单股核对脚本。无需登录或 API Key。也可以[在本机扫描自己的项目](#检查-akshare-脚本)。

## 快速开始

### 1. 获取 API Key

[免注册试查模拟行情](https://quantdash-marketlab.pages.dev/?template=api&utm_source=github) · 查真实日线时，[注册 QuantDash](https://quantdash.net/auth/register/?utm_source=github&utm_medium=readme&utm_campaign=quickstart) 并在控制台的 API Management 页面创建 API Key。

### 2. 创建环境并安装

本仓库当前示例与公开 SDK `0.1.0` 对齐，支持 Python 3.9 及以上版本。

Windows PowerShell：

```powershell
git clone https://github.com/quantdash-net/QuantDash.git
cd QuantDash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS / Linux：

```bash
git clone https://github.com/quantdash-net/QuantDash.git
cd QuantDash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

如果只需要 SDK：

```bash
pip install quantdash==0.1.0
```

### 3. 配置 API Key

不要把 API Key 写入代码或提交到 Git。

Windows PowerShell：

```powershell
$env:QUANTDASH_API_KEY = "your_api_key_here"
```

macOS / Linux：

```bash
export QUANTDASH_API_KEY="your_api_key_here"
```

### 4. 运行示例

```bash
python quickstart.py
```

默认只查询 `600519.SH` 最近 5 根不复权日 K。看到日期、开高低收、成交量和“示例运行成功”即完成首查。盘中最新一根可能尚未收盘。

如需全市场快照且已有[按池权限](https://quantdash.net/pricing/)，运行 `python quickstart.py --all-market`。单股示例不需要按池权限。

## 最小代码示例

```python
from quantdash import QuantDash

qd = QuantDash()  # 自动读取 QUANTDASH_API_KEY

kline = qd.klines.get(
    "600519.SH",
    period="1d",
    count=5,
    adjust="none",
    to_dataframe=True,
)

print(kline[["trade_date", "close"]])
```

复权参数支持：

- `forward`：前复权；
- `backward`：后复权；
- `none`：不复权；
- `forward_additive` / `backward_additive`：加法复权。

## 检查 AKShare 脚本

先[在线查看示例报告](https://quantdash-akshare.caiqing020824.chatgpt.site/report/?from=quantdash)，或查看 [Adapter 项目和兼容范围](https://github.com/quantdash-net/quantdash-akshare-adapter?utm_source=quantdash&utm_medium=readme&utm_campaign=akshare_migration)。要检查自己的代码，请安装 [uv](https://docs.astral.sh/uv/) 和 Git，在原项目目录运行以下命令。首次安装工具和依赖需要联网。扫描时源码留在本地，工具不会修改源文件。

```bash
uvx --from git+https://github.com/quantdash-net/quantdash-akshare-adapter.git@f572e560c536dbb046a7b6d88302f560c02eb753 quantdash-migrate scan . --html
```

打开当前目录下的 `quantdash-migration-report.html`，按「可先对照」「需核对」「保留原调用」查看结果。即使标为「可先对照」，也要先核对同一交易日的复权口径和成交量单位，再决定是否替换。

## 市场与代码格式

| 市场 | 标的池 | 示例 |
| --- | --- | --- |
| A 股 | `CN_Stock` | `600519.SH`、`000001.SZ` |
| ETF | `CN_ETF` | `510300.SH` |
| 港股 | `HK_Stock` | `00700.HK` |
| 美股 | `US_Stock` | `AAPL.US` |

## 多市场同一接口

`multi_market_klines.py` 用同一段代码跑四个市场，只换标的代码：

```bash
python multi_market_klines.py
```

它依次获取 `600519.SH`（A 股）、`510300.SH`（ETF）、`00700.HK`（港股）、`AAPL.US`（美股）的前复权日 K 数据，调用参数全部相同：`period="1d"`、`count=5`、`adjust="forward"`。

## 项目结构

```text
QuantDash/
├── .github/              # CI、Issue 与 PR 模板
├── tests/                # 无需真实 API 的自动化测试
├── check_adjustments.py  # 美股复权日期检查
├── .env.example          # 环境变量示例
├── CHANGELOG.md          # 示例仓库变更记录
├── CONTRIBUTING.md       # 贡献指南
├── LICENSE               # 公开示例代码的 MIT 许可证
├── SECURITY.md           # 安全问题报告方式
├── SDK-NOTICE.md         # 闭源 SDK、服务与数据的许可边界
├── pyproject.toml        # 测试与代码质量配置
├── quickstart.py         # 快速上手示例
├── multi_market_klines.py # 多市场同一接口示例
└── requirements.txt      # 可复现的运行依赖
```

## 常见问题

### 未检测到 API Key

确认变量设置在当前终端会话中：

```powershell
[bool]$env:QUANTDASH_API_KEY
```

### 返回 401 或 403

检查 API Key 是否有效，以及当前套餐是否包含目标接口或市场权限。

### 返回 429

请求频率超过限制。降低调用频率，并按照服务端返回的等待时间重试。

### 返回空 DataFrame

检查标的代码后缀、交易时段、市场权限和查询周期。完整排查方式请参考[官方文档](https://docs.quantdash.net)。

## 安全与免责声明

- 不要在 Issue、日志、截图或示例中提交真实 API Key。
- 行情数据和示例仅用于开发、研究与接口演示，不构成投资建议。
- 安全问题请按照 [SECURITY.md](SECURITY.md) 私下报告。

## 许可证

本仓库中的公开示例代码和仓库工具使用 [MIT License](LICENSE)。

该 MIT 许可证仅覆盖本仓库中的文件，不覆盖单独分发的 QuantDash SDK、API 服务、文档、市场数据、商标或其他专有资产。完整边界请阅读 [SDK-NOTICE.md](SDK-NOTICE.md)。

## 反馈与贡献

- 使用问题或功能建议：提交 [Issue](https://github.com/quantdash-net/QuantDash/issues)；
- 贡献示例与修复：阅读 [CONTRIBUTING.md](CONTRIBUTING.md)；
- SDK 接口文档：[docs.quantdash.net](https://docs.quantdash.net)；
- 官方平台：[quantdash.net](https://quantdash.net)；
- 官方博客：[blog.quantdash.net](https://blog.quantdash.net)。

## 复核美股复权日期

如有美股日线与复权因子权限，运行 `python check_adjustments.py` 可复核 [#12](https://github.com/quantdash-net/QuantDash/issues/12) 的两个样本。脚本按纽约交易日比较前后复权与原始收盘价的比值，检查变化是否仅出现在 SHV.US 的 2026-11-02 和 JEPI.US 的 2026-12-01，并与因子日期核对。日期不符或数据不足时返回非零退出码。
