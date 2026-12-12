# Xiaobin AI Lab | 可运行作品索引

> 2026-12-13。此页记录已找回并提交的原始 HTML；其他研究方向见[完整项目总目录](../docs/PROJECT-PORTFOLIO.md)。

| 项目 | 源码 | 验证状态 |
|---|---|---|
| DamBreak Lab 溃坝 | [独立仓库](https://github.com/tuxiaobin-123/dam-break-lab) | JS 语法通过；Chromium 初始渲染无 pageerror |
| HydroFloat 浮体稳定性 V2.0.1 | [源码](simulation/hydro-float/index.html) | 同上 |
| HydroLab 水跃 V2 | [源码](simulation/hydraulic-jump/index.html) | 同上 |
| AeroLab 汽车空气动力学 | [源码](simulation/aerodynamics/index.html) | 同上 |
| 水工程安全监控平台 | [源码](smart-water/water-safety-demo/index.html) | JS 语法通过；模拟数据 |
| 场的直觉 V3 | [源码](academic/vector-field-lab/index.html) | JS 语法通过；17 个教学场景 |

## 使用方法
下载对应 index.html，用现代浏览器打开。已检查这六个 HTML 的外部 script/link 依赖，未发现外部脚本或样式链接。无需安装构建工具；具体浏览器兼容性仍需验证。

## 限制
初始页面测试不等于所有交互测试，更不代表数值求解、物理模型或真实工程数据已得到验证。所有工程类项目均不得直接用于工程安全决策。尚未部署在线演示。只归档技术原型，不公开私人聊天、个人数据或第三方版权材料。DamBreak 按已指定 MIT 许可发布代码，其他项目不擅自新增开源许可证。

## 第二批历史项目补录
| 项目 | 源码 | 本轮核验 |
|---|---|---|
| 图论算法实验 | [双案例验证](academic/graph-theory/verify.py)、[课堂复现](academic/graph-theory/classroom.py) | 两个 Python 脚本实际运行成功；MST 63 km，最短路 24 h；断言通过 |
| 逻辑谬误对战道场 | [HTML](academic/fallacy-dojo/index.html) | JS 语法通过；交互未全面测试 |
| 外卖算法审计 V1.0 | [HTML](data/delivery-algorithm-audit/index.html) | JS 语法通过；记录默认本地保存，未上传用户实验记录 |

图论运行：`pip install networkx matplotlib`，随后执行对应 Python 文件。
截至本轮共有 9 个已归档项目（10 份源码文件），并非全部历史项目。

## 全量恢复阶段：新增五个项目

| 项目 | 源码 | 状态 |
|---|---|---|
| ContractGuard AI V1 | [源码](ai/contract-guard/archive/v1.html) | 早期合同风险审查原型；V2–V5 ZIP 已找回，待迁移 |
| Kinetic Gas Lab | [源码](academic/kinetic-gas-lab/index.html) | 气体分子运动教学模拟 |
| Frontier LLM Benchmark Lab | [源码](ai/frontier-llm-benchmark/index.html) | 模型评测可视化原型；指标未独立复核 |
| 现金流预测模型 | [源码](finance/cash-flow-model/index.html) | 模型示例，不构成投资建议 |
| AI 成长导航员 | [源码](ai/growth-navigator/index.html) | 教育应用 MVP；用户档案不上传 |

本轮新增版本与原型仅校验读取完整性及常见凭证格式，未进行完整功能、科学性或安全审计。历史版本：[DamBreak](https://github.com/tuxiaobin-123/dam-break-lab/tree/main/archive)、[HydroFloat](simulation/hydro-float/archive/)、[HydroLab](simulation/hydraulic-jump/archive/)、[AeroLab](simulation/aerodynamics/archive/)、[Vector Field](academic/vector-field-lab/archive/)。累计 14 个源码项目、30 个源码文件（含 15 个历史版本及图论的两个文件）。

[完整恢复索引与迁移边界](../docs/RECOVERY-MANIFEST.md)
