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
