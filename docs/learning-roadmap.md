# HCIP-Datacom 学习路线（可执行版）

时间锚点：截至 2026-12-09。考纲/费用随时间变化，执行前先核对华为人才在线与 Pearson VUE 预约页。

## 0. 开工前确认（30 分钟）

1. 确认目标方向：无明确岗位背景选 `H12-831`（高级路由交换），通用性最强。
2. 确认版本：HCIP 按官网现行 `V1.0` 大纲备考（全文见 `exam-syllabus-h12-821.md` 与 `exam-syllabus-h12-831.md`）；HCIA/HCIE 的 V2.0 改版不要外推到 HCIP。旧教材先核对章节再买。
3. 确认科目：`H12-821`（核心技术）+ 选考，共两门笔试。
4. 确认预算：美元标示 300 + 180；人民币按结算页，不按文章固定数字。
5. 确认期限：首门通过后 18 个月内完成另一门；证书 3 年有效。

## 1. 基础补齐（2–3 周，有 HCIA 基础可跳过）

- TCP/IP、子网划分、IPv6 基础
- VLAN / Trunk / Eth-Trunk / STP-RSTP-MSTP
- 静态路由、OSPF 基础、ACL、NAT、DHCP
- VRP 基本命令与排错思路

实验：VLAN 间路由、单区域 OSPF、ACL/NAT 各做一遍，能独立排连通性故障。

## 2. H12-821 核心（4–8 周）

先理论后实验。理论学习按占比主轴推进（进度见 `../notes/learning-progress.md`）：OSPF 16% → BGP 17% → 路由和流量控制 10% → 其余。已完成课次：第 1 课 OSPF（`../notes/lesson-01-ospf.md`，含自测题）。

按大纲分块推进（完整章节树见 `exam-syllabus-h12-821.md`）：

| 模块 | 重点 |
| --- | --- |
| 路由 | OSPF 高级、IS-IS、BGP 邻居与选路、路由策略、前缀列表、Community |
| 交换 | VLAN 进阶、STP 优化、链路聚合、堆叠 |
| 可靠性 | VRRP、BFD、Smart Link |
| MPLS | 标签转发、LDP、MPLS VPN、VRF、RD/RT |
| 组播 | IGMP、PIM-DM/SM、RP |
| 安全与管理 | AAA、ACL、防火墙、VPN 基础、SNMP/NTP/Syslog/Telemetry |
| 自动化 | Python 基础、NETCONF、YANG、RESTful、Ansible |
| 新场景 | WLAN、数据中心网络、VXLAN 基础 |

实验环境：eNSP（Windows）或华为云实验环境。安装卡点按「软件版本 → 防火墙 → 虚拟化 → 内核安全」逐项排查。

### Mac 用户注意（截至 2026-12-09）

华为没有官方 macOS 原生版模拟器。

| 环境 | Mac 可用性 | 说明 |
| --- | --- | --- |
| 旧版 eNSP | 无原生版 | 仅 Windows，依赖 VirtualBox/WinPcap；M 系列芯片不支持 VirtualBox。华为 2019 年停止公开下载，现主要面向渠道伙伴 |
| eNSP Pro | 无 Mac 安装包 | 本地版为虚机镜像，权限限认证级合作伙伴；云化方式需渠道资格。网传「eNSP Pro .dmg 原生支持 Apple Silicon」与官方权限口径冲突，不采信 |
| 华为云实验平台 | 浏览器可用 | 最省事；命令/版本贴近现网，多数需购买实验时长 |
| HCL（华三） | 无原生版 | 官方仅 Windows，Mac 需虚拟机 |
| GNS3 / EVE-NG | 间接可用 | 需 Docker/UTM 跑 Ubuntu，配置复杂 |

推荐顺序（Mac / Apple Silicon）：

1. 华为云实验平台（浏览器）做 HCIP 高阶实验：BGP 高级属性、组播、QoS、可靠性。
2. Windows 云电脑（4 核 8G，Server 2016/2019）远程桌面跑 eNSP，做基础拓扑。
3. Intel Mac 可用 Parallels/VMware Fusion 装 x86 Windows；M 系列不建议在 ARM Windows 里跑 eNSP。

时效边界：版本、下载权限与平台计费以华为官网及所用平台当前说明为准。

## 3. 选考专项（3–4 周，以 H12-831 为例，大纲见 `exam-syllabus-h12-831.md`）

- IGP / BGP 高级特性、路由反射器、联盟
- IPv6 路由、MPLS VPN 部署与跨域
- SDN / EVPN / VXLAN
- 复杂网络故障定位、网络割接

## 4. 综合实验（持续进行）

把多个协议串进同一拓扑，主动制造故障再排错：

- OSPF 多区域 + 特殊区域 + 重分发 + 路由汇总
- IS-IS 多区域与路由渗透
- BGP 邻居、属性选路、路由反射
- 路由策略与策略路由过滤
- MPLS VPN 跨域
- VRRP + BFD + Eth-Trunk 联动
- PIM-SM 与 RP

练法：每配完一步就断邻居、改错掩码、注入错误路由，看现象和控制台提示。比照手册通一遍更有效。

## 5. 模拟冲刺（2 周）

- 每章学完做章节题；错题回教材或实验验证原因
- 考前 2 周整套模拟、限时做题
- 不背答案；拖拽题和填空题提前熟悉命令与术语
- 整理错题本，区分「概念不清」还是「拓扑分析不足」

## 资料

- 华为人才在线（官方大纲、学习材料）：<https://e.huawei.com/cn/talent/>（SPA 动态页，需浏览器登录查看；静态抓取读不到正文）
- H12-821 大纲全文：`exam-syllabus-h12-821.md`（第三方来源，已降权，版本须官网核对）
- H12-831 大纲全文：`exam-syllabus-h12-831.md`（同上）
- 真题 / 题库来源清单：`exam-questions-sources.md`（官方无真题下载，含 B站视频分级与交叉验证）
- B站字幕题目示例：`../notes/bili-real-question-examples.md`（IS-IS ATT、PIM Hello、AS_PATH 正则等）
- 华为产品文档（查命令、特性、配置案例）
- 华为认证配套官方学习指南 / 实验手册
- 交互式调研汇报：`HCIP数通学习路线-三层调研汇报.html`（34 个视频、142 条评论、160 条弹幕、66 条可溯源一手语料、16 条独立结论）

## 报名流程

1. 注册华为账号并完成实名认证。
2. 华为人才在线 → 认证 → 职业认证 → Datacom → HCIP，核对科目代码与版本。
3. 跳转 Pearson VUE，选科目、语言、考点/线上监考、日期。
4. 支付并保存预约确认信。
5. 携带有效身份证件参加考试；通过后按官网指引下载电子证书。

注意：中国大陆考生不能通过 OnVUE 远程监考参加华为认证考试（以预约页当前规则为准）；改期/取消遵守 Pearson VUE 时限，缺考费用不退。
