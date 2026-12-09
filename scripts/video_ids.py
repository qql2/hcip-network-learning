"""B 站视频清单：评论采集与弹幕采集共用，避免两个脚本列表漂移。

截至 2026-12-09，共 34 个视频。分组：
- 基础入门/系统课（含实验、模拟器）
- 技术专题讲解（OSPF/BGP/MPLS/组播/QoS/VXLAN 等，与大纲知识点对应）
- 备考经验/考务信息
- 真题/题库讲解
- 引流类（保留作反面样本，报告中降权或过滤）
"""

VIDEOS = [
    # 基础入门 / 系统课 (12)
    ("BV1Vf421f7UR", "基础入门到进阶 333 集"),
    ("BV1DfUfY7EEX", "HCIP+HCIE 学习备考路线"),
    ("BV1E4uR61EqM", "2026 600 集网工入门到精通"),
    ("BV1eTh76nECH", "2026 新版 HCIA/HCIP 核心"),
    ("BV1jCdcBME6C", "eNSP 安装教程"),
    ("BV1qFp36HEHB", "华为 Datacom 数通认证教程"),
    ("BV1Wo4y1W7BG", "398 集 HCIA/HCIP/HCIE 系统课"),
    ("BV1eWQtBwEHv", "00 后在职 2 个月速通 HCIP 经验"),
    ("BV1RyKQ6RE8D", "HCIP 自学可以过吗 / 过来人经验"),
    ("BV1TMHQ6LEFT", "HCIP 过了但题库几乎一样（争议）"),
    ("BV1xN4y1b7zU", "HCIA/HCIP 考试一句话说明"),
    ("BV1TEgk64EMN", "备考 Datacom 完整考试流程梳理"),
    # 技术专题讲解 (13)
    ("BV1VNt3e7EHG", "MPLS VPN 技术原理与配置合集"),
    ("BV1L3pTeFEde", "IP 组播 IGMP PIM 协议讲解合集"),
    ("BV1tMyGYwEmU", "VRRP/BFD/SDN/VXLAN/NFV 技术合集"),
    ("BV1DSQLBREr2", "动画讲解 OSPF 路由协议"),
    ("BV14atjzCExG", "华为 QoS 技术讲解合集"),
    ("BV15M9dYWE2A", "誉天 MPLS LDP 原理与配置高频考点"),
    ("BV1x3QeBeE7C", "动画讲解 BGP 路由协议"),
    ("BV13DURYNETY", "跨域 VPN OptionA-B-C 方案讲解"),
    ("BV13Cd4BPEVj", "动画讲解 MPLS 协议"),
    ("BV1ZL4y1J7Fy", "HCIP-Datacom 考试技术重点"),
    ("BV1JpSYBnECc", "企业网络设计实战指南（HCIP/HCIE 适配）"),
    ("BV1YS4y1a7m5", "H12-821 实验讲解 BGP 选路"),
    ("BV1uJWgz9Ed7", "数通 HCIP Advanced 11-13"),
    # 真题 / 题库讲解 (7)
    ("BV1xFrQYFEu7", "婷姐 H12-821 真题逐题讲解"),
    ("BV1BBpozAEwD", "网工老郑 H12-831 BGP 专题逐题讲解"),
    ("BV1F5KD6tEXk", "HCIP 过了但觉得恶心：题库一毛一样"),
    ("BV1SFx96AEHn", "2 个月考过 HCIP：备考强度经验"),
    ("BV1w65azjEYa", "2025 新版数通题库讲解，含历年真题"),
    ("BV1C4421U7jj", "小白考 HCIP 数通大概要备考多久"),
    ("BV1sw9MBaENq", "2026 HCIP 报考指南与新变动"),
    # 精讲课程 / 引流对照 (2)
    ("BV1mCxM6KEqF", "2026 HCIP 精讲班：821+831"),
    ("BV1Ktps66EoX", "2026 零基础入门到上岸"),
]

BVIDS = [bvid for bvid, _ in VIDEOS]
