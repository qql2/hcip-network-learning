# HCIP 网络工程（华为数通）学习项目

目标：系统学习 HCIP-Datacom，完成备考并取证。学习顺序按「基础回顾 → H12-821 核心 → 选考专项 → 综合实验 → 模拟冲刺」推进。

## 学习进度（2026-12-09 开课）

- 先理论后实验。进度追踪：`notes/learning-progress.md`。
- 第 1 课 OSPF 核心知识（16%）已完成：`notes/lesson-01-ospf.md`（含 12 道自测题）。
- 下一课：BGP 核心知识（17%）。

## 当前结论（时间锚点：2026-12-09）

- 取证结构：`H12-821` 核心技术 + 一门选考（通用路线选 `H12-831`），两门笔试，各 90 分钟，600/1000 合格。
- 费用口径：标示 `300 + 180 = 480 美元`；人民币折算各渠道约 2800–4200 元，以 Pearson VUE 结算页为准。
- 版本：HCIP 现行大纲为 V1.0（H12-821 / H12-831 全文已收）；网传“HCIP V2.0 取消高级路由交换”来自 HCIE 权重表，未获官方大纲证实。HCIA V1.0 已于 2026-06-30 下线、HCIE V1.0 于 2027-03-31/04-01 下线，均不等于 HCIP 换版。
- 周期：在职每天 1–2 小时，2–4 个月；理论与实验 6:4。
- 期限：首门通过后 18 个月内完成另一门；证书 3 年有效，可重认证。

## 语料规模（2026-12-09）

- 视频：34 个（基础课 12 / 技术专题 13 / 真题题库 7 / 精讲引流 2）；采集评论 142 条（含子评论）、弹幕 160 条（其中 56 条集中在单个视频，20 个视频无弹幕）
- 报告内一手语料：66 条（评论 + 弹幕 + 字幕 + 两科大纲全文摘录）；独立二手结论：16 条；互斥关注点：6 个；引用正反比 49:9（脚本自动核算）
- 总账：66 = 可判定 52（有理 34 / 需限定 18）+ 过滤 14；时效 29 + 24 + 9 + 4 = 66

## 目录

| 路径 | 作用 |
| --- | --- |
| `docs/HCIP数通学习路线-三层调研汇报.html` | 单文件交互式调研汇报，双击可开，默认折叠、逐层溯源 |
| `docs/learning-roadmap.md` | 可执行学习路线、资源与实验清单 |
| `docs/exam-syllabus-h12-821.md` | H12-821 核心科目 V1.0 大纲全文、占比与核对动作 |
| `docs/exam-syllabus-h12-831.md` | H12-831 高级路由交换 V1.0 大纲全文、占比与核对动作 |
| `docs/exam-questions-sources.md` | 历年真题 / 练习题库来源清单，含分级、题量、日期与使用边界 |
| `docs/bili-video-corpus.md` | 34 个 B 站视频语料清单、分组与采样边界 |
| `data/bili_comments.json` | B 站一手评论语料（含 rpid、赞数、来源日期） |
| `data/bili_danmaku.json` | B 站一手弹幕语料（含 dmid、视频内时间、发送日期） |
| `scripts/video_ids.py` | 34 个视频共享清单（评论/弹幕采集共用） |
| `scripts/fetch_bili_comments.py` | 重新采集 B 站评论 |
| `scripts/fetch_bili_danmaku.py` | 重新采集 B 站弹幕 |
| `scripts/build_report.py` | 重新生成 HTML 汇报，自动核算全局总账 |
| `notes/bili-real-question-examples.md` | B站字幕提取的真题讲解示例（少量，用于熟悉题型） |
| `notes/learning-progress.md` | 8 课学习进度追踪与每课固定动作 |
| `notes/lesson-01-ospf.md` | 第 1 课 OSPF 核心知识：机制、LSA、计算、特殊区域、自测题 |

## 更新流程

```bash
python3 scripts/fetch_bili_comments.py   # 刷新评论语料
python3 scripts/fetch_bili_danmaku.py    # 刷新弹幕语料
python3 scripts/build_report.py          # 重新生成汇报（总账自动重算）
```

手工更新网页资料时，编辑 `scripts/build_report.py` 顶部的 `E`（一手语料）、`C`（二手结论）、`F`（关注点）三段数据后重跑即可。

## 时效与口径声明

- 所有引用带来源日期；日期不明降权，过期来源只作历史背景。
- 华为人才在线为动态页面，本次静态抓取未取到认证条目；科目、费用、版本以华为人才在线与 Pearson VUE 预约页为准。
- 第三方培训机构文章（SPOTO / 希赛 / 誉天 / 腾科）均带招生背景，涉及「含金量」「培训周期」的结论已标注降权。

## 官方入口

- 华为人才在线：<https://e.huawei.com/cn/talent/>
- Pearson VUE 华为认证：<https://www.pearsonvue.com.cn/huawei>
