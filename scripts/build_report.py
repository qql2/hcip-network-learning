#!/usr/bin/env python3
"""从一手语料/结论/关注点数据生成单文件三层加工链 HTML 汇报。

输出：docs/HCIP数通学习路线-三层调研汇报.html
所有总账数字由本脚本计算，避免手工核算出错。
"""

import html
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "HCIP数通学习路线-三层调研汇报.html"
ANCHOR = "2026-12-09"
CRAWL = "2026-12-09"

# ---------------------------------------------------------------- 一手语料
# kind: 评论 / 字幕 / 网页；verdict: 有理 / 需限定 / 无理 / 过滤
# fresh: 当前有效 / 需限定 / 已过期 / 日期不明
E = [
    dict(id="A01", kind="评论", text="up 我看你视频学习到小型网络综合实验那块内外网配置都是正确的但是到内网转外网的那个路由器 NAT命中不了导致内外网无法ping通，我的ensp安装有问题路由器只能用基础路由器我怀疑是基础路由器无法使用你视频中的命令，ensp我重装了三遍外加重装了一次系统严格按照你ensp安装视频安装的，如果可以的希望你能帮我远程装一下ensp", source="B站视频《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="215830926608", likes=4, date="2024-04-07", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A02", kind="评论", text="你这是ensp没有安装好的问题，可以检测下软件版本，防火墙是否关闭，虚拟化是否开启，内核安全有没有关等再不行，可以换个老点的win10系统试试", source="B站视频《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="215833137312", likes=1, date="2024-04-07", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A03", kind="评论", text="[热词系列_三连]+评论区回复  “1 ” ，然后私信发我个  “1”  自动获取！", source="B站视频《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="214503953808", likes=11, date="2024-03-29", fresh="已过期", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A04", kind="评论", text="666求 安装包", source="B站视频《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="217856239024", likes=2, date="2024-04-21", fresh="已过期", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A05", kind="评论", text="哇塞，讲的真好，太适合小白了[呲牙]", source="B站视频《【2026最新】从零开始手把手教你学网络工程师》", url="https://www.bilibili.com/video/BV1E4uR61EqM/", rpid="318178069201", likes=1, date="2026-10-25", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A06", kind="评论", text="华为认证丨HCIA丨HCIP丨HCIE丨数通工程师丨网络工程师零基础入门到进阶必学教程！\n视频配置eNSP安装包+笔记＋资料+题库已经整理好了！！！\n可以戳这里获取：https://www.bilibili.com/read/cv41997722/?jump_opus=1", source="B站视频《【最新版】华为模拟器eNSP安装教程和使用指南》", url="https://www.bilibili.com/video/BV1jCdcBME6C/", rpid="301634023264", likes=0, date="2026-05-07", fresh="当前有效", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A07", kind="字幕", text="那么HCIP的话学习的话呢，咱们会持续两个半月的时间啊，两个半月的时间", source="B站视频字幕《B站最通俗易懂的华为认证数通网络技术入门课》", url="https://www.bilibili.com/video/BV1DfUfY7EEX/", rpid="—（字幕，无 rpid）", likes=0, date="2024-11-19", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A08", kind="字幕", text="当然啦，那么HCIP啊，咱们说考试的话，它分了两门啊，一个是821，一个是831啊，一个是核心的知识，一个是速通专业的这么一个方向", source="B站视频字幕《B站最通俗易懂的华为认证数通网络技术入门课》", url="https://www.bilibili.com/video/BV1DfUfY7EEX/", rpid="—（字幕，无 rpid）", likes=0, date="2024-11-19", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A09", kind="字幕", text="对于HCIA的话，咱们不建议大家去考这个认证证书啊，可就是说这个含金量太低是吧，含金量太低", source="B站视频字幕《B站最通俗易懂的华为认证数通网络技术入门课》", url="https://www.bilibili.com/video/BV1DfUfY7EEX/", rpid="—（字幕，无 rpid）", likes=0, date="2024-11-19", fresh="需限定", verdict="需限定", filt="无"),
    dict(id="A10", kind="字幕", text="那么这个至少呢，要完成HCIP的这么一个学习 ... 我们先要得到一个IP证书，可以先入门先入门", source="B站视频字幕《B站最通俗易懂的华为认证数通网络技术入门课》", url="https://www.bilibili.com/video/BV1DfUfY7EEX/", rpid="—（字幕，无 rpid）", likes=0, date="2024-11-19", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A11", kind="字幕", text="那么HCIP的话 ... MSTP原理与配置 ... OSPF原理配置专题 ... BGP协议专题 ... 路由控制策略 ... IPV6的地址与配置防火墙的技术 ... 中大型WLAN", source="B站视频字幕《B站最通俗易懂的华为认证数通网络技术入门课》", url="https://www.bilibili.com/video/BV1DfUfY7EEX/", rpid="—（字幕，无 rpid）", likes=0, date="2024-11-19", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A12", kind="网页", text="考试科目代码考试费核心技术H12-821300美元高级路由交换H12-831180美元两门合计—480美元", source="SPOTO《2026年HCIP-Datacom考试科目及费用：考几门？一共多少钱？》", url="https://www.spoto.net/cloud/12863.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-23", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A13", kind="网页", text="华为考试未通过后，重新预约同一考试须间隔至少7个自然日。", source="SPOTO《2026年HCIP-Datacom考试科目及费用》", url="https://www.spoto.net/cloud/12863.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-23", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A14", kind="网页", text="华为建议考生具备相应基础，但报考HCIP-Datacom并不强制要求事先取得HCIA证书；HCIP证书也不是报考HCIE的强制前置条件。", source="SPOTO《2026年HCIP-Datacom考试科目及费用》", url="https://www.spoto.net/cloud/12863.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-23", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A15", kind="网页", text="核心必修HCIP-Datacom-Core TechnologyH12-821选考方向HCIP-Datacom-Advanced Routing & Switching TechnologyH12-831选考方向HCIP-Datacom-Campus Network Planning and DeploymentH12-841选考方向HCIP-Datacom-WAN Planning and DeploymentH12-851选考方向HCIP-Datacom-SD-WAN Planning and DeploymentH12-861选考方向HCIP-Datacom-Network Automation DeveloperH12-881", source="SPOTO《HCIP-Datacom考什么？考试科目和学习内容整理》", url="https://www.spoto.net/cloud/12820.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-08", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A16", kind="网页", text="每天1–2小时，持续2–4个月。理论与实验比例建议6:4或5:5。最后2周减少新知识，主攻错题、弱项和模拟。", source="SPOTO《HCIP-Datacom考什么？考试科目和学习内容整理》", url="https://www.spoto.net/cloud/12820.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-08", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A17", kind="网页", text="HCIP单科考试费常见参考为300美元左右，中国区约1400元人民币/门。由于需要核心 + 选考两门，总费用通常约2800元人民币。", source="SPOTO《HCIP-Datacom考什么？考试科目和学习内容整理》", url="https://www.spoto.net/cloud/12820.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-08", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A18", kind="网页", text="题库适合查漏，不适合替代理解。错题必须回到教材或实验验证原因。", source="SPOTO《HCIP-Datacom考什么？考试科目和学习内容整理》", url="https://www.spoto.net/cloud/12820.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-08", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A19", kind="网页", text="两门考试均为 90 分钟机考、满分 1000 分、600 分合格，无强制先后顺序，但通过其中一门后须在 18 个月内通过另一门。", source="誉天教育《华为数通认证考试全攻略（2026 V2.0 版）》", url="https://www.yutianedu.com/datapass/info.aspx?itemid=2739", rpid="—（网页，无 rpid）", likes=0, date="2026-10-15", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A20", kind="网页", text="HCIE-Datacom V2.0（中文版）于 2026 年 6 月 30 日正式上线，传统路由交换模块整体剔除，园区网络、广域承载（SRv6）与网络智能运维成为新考核重心；V1.0 将于 2027 年 3 月 31 日下线", source="誉天教育《华为数通认证考试全攻略（2026 V2.0 版）》", url="https://www.yutianedu.com/datapass/info.aspx?itemid=2739", rpid="—（网页，无 rpid）", likes=0, date="2026-10-15", fresh="需限定", verdict="需限定", filt="无"),
    dict(id="A21", kind="网页", text="HCIA-DatacomV1.0已于2026年6月30日下线,目前按V2.0备考;HCIE-DatacomV1.0将于2027年4月1日下线", source="希赛网《华为数通Datacom：岗位最多的入口，到底考什么》（仅搜索摘要，正文反爬未取到）", url="https://www.educity.cn/hwrz/5547510.html", rpid="—（网页，无 rpid）", likes=0, date="日期不明", fresh="日期不明", verdict="需限定", filt="无"),
    dict(id="A22", kind="网页", text="H12-821 HCIP-Datacom-Core Technology 90分钟 60题 600/1000 200 USD", source="SPOTO《没有HCIA可以直接考HCIP吗？应该怎么规划学习路径》（正文日期未标注）", url="https://www.spoto.net/cloud/12813.html", rpid="—（网页，无 rpid）", likes=0, date="日期不明", fresh="日期不明", verdict="需限定", filt="无"),
    dict(id="A23", kind="网页", text="考试费用单科目费用约2100元人民币,两门总费用约4200元(具体以官方为主)。", source="腾科IT教育《华为数通HCIP证书报考流程详解（2026年客观版）》（日期未标注）", url="https://www.togogo.net/news/7067.html", rpid="—（网页，无 rpid）", likes=0, date="日期不明", fresh="日期不明", verdict="需限定", filt="无"),
    dict(id="A24", kind="网页", text="H12-871 SD-WAN 广域互联、Overlay、策略编排 做分支互联项目", source="希赛网《华为HCIP-Datacom数通方向：考什么、怎么学、值不值得考》（仅搜索摘要）", url="https://www.educity.cn/hwrz/5547155.html", rpid="—（网页，无 rpid）", likes=0, date="日期不明", fresh="日期不明", verdict="过滤", filt="偷换概念"),
    dict(id="A25", kind="网页", text="页面标题：华为人才在线；正文仅返回“联系我们”。页面为动态渲染，静态抓取无法读取认证条目。", source="华为人才在线（官方入口，动态页面）", url="https://e.huawei.com/cn/talent/", rpid="—（网页，无 rpid）", likes=0, date=CRAWL, fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A26", kind="网页", text="HCIP证书有效期通常为3年 ... 通常可通过H12-821或任一选考科目完成重认证。", source="SPOTO《HCIP-Datacom考什么？考试科目和学习内容整理》", url="https://www.spoto.net/cloud/12820.html", rpid="—（网页，无 rpid）", likes=0, date="2026-10-08", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A27", kind="字幕", text="我是西赛学员陈洁花，于2026年1月加入西撒网学习华为认证，目前已经考取HCIP证书 ... 考前老师还会给我们进行模拟测试，班主任给我定制了备考计划 ... 评论留言111即可全部免费打包带走", source="B站视频字幕《2026年成功拿下HCIP！00后在职2个月速通HCIP》", url="https://www.bilibili.com/video/BV1eWQtBwEHv/", rpid="—（字幕，无 rpid）", likes=0, date="2026-04-13", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A28", kind="字幕", text="平时上班只能零零散散学点东西，没有完整的学习思路，知识点乱得一团糟，网上找的资料东一块西一块，理论勉强能看懂，真到实操处理复杂网络故障的时候，完全束手无策", source="B站视频字幕《华为hcip自学可以过吗？听一听过来人的经验》", url="https://www.bilibili.com/video/BV1RyKQ6RE8D/", rpid="—（字幕，无 rpid）", likes=0, date="2026-06-29", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A29", kind="字幕", text="这里面会分为两个模式，一个是考试模式，一个是练习模式 ... 考试模式没有解析 ... 练习模式 ... 可以去看到他的解析", source="B站视频字幕《华为认证数通HCIP过了，但我觉得恶心》（题库工具演示）", url="https://www.bilibili.com/video/BV1TMHQ6LEFT/", rpid="—（字幕，无 rpid）", likes=0, date="2026-10-08", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A30", kind="评论", text="按照VUE考场的最新要求，只要带着在有效期内的身份证原件就可以参加考试，不像以前必须要两个证件，其他规则基本不变~", source="B站视频《(建议1.25倍速)华为HCIA/HCIP认证考试一句话说明》", url="https://www.bilibili.com/video/BV1xN4y1b7zU/", rpid="252937696305", likes=1, date="2025-01-26", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A31", kind="评论", text="就业方向是什么，新生不懂", source="B站视频《【共398集】网络工程师基础入门到就业必学教程》", url="https://www.bilibili.com/video/BV1Wo4y1W7BG/", rpid="160449688688", likes=0, date="2023-04-12", fresh="已过期", verdict="需限定", filt="无"),
    dict(id="A32", kind="评论", text="666", source="B站视频《华为认证数通HCIP过了，但我觉得恶心》", url="https://www.bilibili.com/video/BV1TMHQ6LEFT/", rpid="320410529152", likes=1, date="2026-10-11", fresh="当前有效", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A33", kind="评论", text="宝子们，HCIP资料共享哦！有华为认证题库、知识点集锦、思维导图、软件安装包、命令实验工具、网工技术手册等，一键三连+扣“666”获取呦！", source="B站视频《华为hcip自学可以过吗？听一听过来人的经验》", url="https://www.bilibili.com/video/BV1RyKQ6RE8D/", rpid="307405141712", likes=0, date="2026-06-29", fresh="当前有效", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A34", kind="评论", text="视频配置网络工程师物料已打包 / 三联+留言掉落~（关注UP快速获取）[给心心][给心心][给心心]", source="B站视频《2026年成功拿下HCIP！00后在职2个月速通HCIP》", url="https://www.bilibili.com/video/BV1eWQtBwEHv/", rpid="298745398800", likes=1, date="2026-04-13", fresh="当前有效", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A35", kind="评论", text="搞个大的兄弟们！全部课程笔记+课程大纲+实验手册+思科华为双厂模拟器安装包+NA/IP题库+TCP/IP电子书+实战全集课程，全部无门槛免费下载，把工资卷上去！把培训费卷到零！ / 下载方式①：+VX：Tigerlab77", source="B站视频《【共398集】网络工程师基础入门到就业必学教程》", url="https://www.bilibili.com/video/BV1Wo4y1W7BG/", rpid="158487198800", likes=2, date="2023-03-30", fresh="已过期", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A36", kind="评论", text="这个知识真的很有用。", source="B站视频《(建议1.25倍速)华为HCIA/HCIP认证考试一句话说明》", url="https://www.bilibili.com/video/BV1xN4y1b7zU/", rpid="199584510608", likes=1, date="2023-12-21", fresh="已过期", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A37", kind="弹幕", text="是考华为的好，还是思科的好？", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745703124986624", likes=0, date="2024-03-29", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A38", kind="弹幕", text="ie难考吗", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745697873718016", likes=0, date="2024-03-29", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A39", kind="弹幕", text="工资挺高的啊", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745697060023040", likes=0, date="2024-03-29", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A40", kind="弹幕", text="笔试难吗", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745692916050688", likes=0, date="2024-03-29", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A41", kind="弹幕", text="学到了，刚好不是很了解这个，讲的很清楚", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745684611328768", likes=0, date="2024-03-29", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A42", kind="弹幕", text="数通方向吗", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745681843088128", likes=0, date="2024-03-29", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A43", kind="弹幕", text="大学生", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745751434980096", likes=0, date="2024-04-16", fresh="需限定", verdict="需限定", filt="无"),
    dict(id="A44", kind="弹幕", text="社会人", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745752483556096", likes=0, date="2024-04-29", fresh="需限定", verdict="需限定", filt="无"),
    dict(id="A45", kind="弹幕", text="考试不难", source="B站弹幕《华为hcip自学可以过吗？听一听过来人的经验》", url="https://www.bilibili.com/video/BV1RyKQ6RE8D/", rpid="dmid:2145185787950643712", likes=0, date="2026-06-30", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A46", kind="弹幕", text="三连求资料", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745707327679232", likes=0, date="2024-03-29", fresh="已过期", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A47", kind="弹幕", text="\"网工学习路线图\"+\"ENSP安装包\"等资料评论区获取！", source="B站弹幕《【全333集】网络工程师从基础入门到进阶必学教程》", url="https://www.bilibili.com/video/BV1Vf421f7UR/", rpid="dmid:1876745702512618240", likes=0, date="2024-03-29", fresh="已过期", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A48", kind="弹幕", text="这是我能看的嘛？！", source="B站弹幕《【2026最新】从零开始手把手教你学网络工程师》", url="https://www.bilibili.com/video/BV1E4uR61EqM/", rpid="dmid:2174849419588662784", likes=0, date="2026-08-10", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A49", kind="网页", text="华为认证HCIP-Datacom-Core Technology V1.0 考试大纲：H12-821，300USD，90min，600/1000；知识点占比 BGP核心知识17%、OSPF核心知识16%、路由和流量控制10%等13个模块。", source="SPOTO《HCIP-Datacom-Core Technology V1.0 考试大纲》（授权培训伙伴，已降权）", url="https://www.spoto.net/knowledge/examsyllabus/hcipsexam/3748.html", rpid="—（网页，无 rpid）", likes=0, date="2026-04-29", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A50", kind="网页", text="华为认证HCIP-Datacom-Advanced Routing Switching Technology V1.0 考试大纲：H12-831，180USD，90min，600/1000；知识点占比 IPv6路由20%、MPLS技术19%、IGP高级特性17%等8个模块。", source="SPOTO《HCIP-Datacom-Advanced Routing & Switching Technology V1.0 考试大纲》（授权培训伙伴，已降权）", url="https://www.spoto.net/knowledge/network/tecpopular/3743.html", rpid="—（网页，无 rpid）", likes=0, date="2026-04-29", fresh="当前有效", verdict="有理", filt="无"),
    # 34 视频扩容后新增（A51–A66）：技术专题评论 / 真题时效疑问 / 大纲对应字幕
    dict(id="A51", kind="评论", text="说的太多，没有抓包讲解，等于零", source="B站视频《华为IP组播IGMP PIM协议讲解合集》（技术专题）", url="https://www.bilibili.com/video/BV1L3pTeFEde/", rpid="262502275296", likes=1, date="2025-05-10", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A52", kind="评论", text="抓包才是本体，其他都是铺垫", source="B站视频《华为IP组播IGMP PIM协议讲解合集》（技术专题）", url="https://www.bilibili.com/video/BV1L3pTeFEde/", rpid="320971614481", likes=0, date="2026-11-22", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A53", kind="评论", text="听了半天，硬是不知道怎么配[笑哭]", source="B站视频《华为QOS技术讲解合集》（技术专题）", url="https://www.bilibili.com/video/BV14atjzCExG/", rpid="273551180560", likes=0, date="2025-08-22", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A54", kind="评论", text="cbq在那个设备里面有？", source="B站视频《华为QOS技术讲解合集》（技术专题）", url="https://www.bilibili.com/video/BV14atjzCExG/", rpid="270499821137", likes=0, date="2025-08-08", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A55", kind="评论", text="意思是SDN类似AC和AP的形式外加可以在SDN控制器上跑各种自动化脚本进行编程，从而进行自动化运维是吧", source="B站视频《华为VRRP/BFD/SDN/VXLAN/NFV技术讲解合集》", url="https://www.bilibili.com/video/BV1tMyGYwEmU/", rpid="277116439681", likes=0, date="2025-10-09", fresh="需限定", verdict="需限定", filt="无"),
    dict(id="A56", kind="评论", text="怎么看题库改了没，急急急下个月就要考试了", source="B站视频《最新版华为数通HCIP认证题库H12-821真题讲解》", url="https://www.bilibili.com/video/BV1xFrQYFEu7/", rpid="256325984849", likes=1, date="2025-03-06", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A57", kind="评论", text="都是人家考完把题目带出来的，这种事情还用不上内鬼", source="B站视频《华为认证hcip过了，但我觉得恶心。。。这题库简直一毛一样》", url="https://www.bilibili.com/video/BV1F5KD6tEXk/", rpid="307785829680", likes=0, date="2026-07-03", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A58", kind="评论", text="这不是内鬼是什么[doge][doge][doge]", source="B站视频《华为认证hcip过了，但我觉得恶心。。。这题库简直一毛一样》", url="https://www.bilibili.com/video/BV1F5KD6tEXk/", rpid="323752968240", likes=0, date="2026-11-12", fresh="当前有效", verdict="需限定", filt="无"),
    dict(id="A59", kind="字幕", text="动态路由协议通常分为两种类型：距离矢量路由协议和链路状态路由协议，典型代表分别是RIP协议和OSPF协议。OSPF建立路由表的过程包括建立邻居关系、建立邻接关系交互链路状态公告同步链路状态数据库、基于SPF算法得出最短路径树。OSPF网络可以划分成多个区域，非骨干区域一定要与骨干区域相连。", source="B站视频字幕《动画讲解OSPF路由协议》（对应 H12-821 OSPF 16%）", url="https://www.bilibili.com/video/BV1DSQLBREr2/", rpid="—（字幕，无 rpid）", likes=0, date="2026-04-15", fresh="当前有效", verdict="有理", filt="无"),
    dict(id="A60", kind="字幕", text="BGP选路要比较十三条规则：先看协议首选值，再看本地优先级，然后是手动聚合、自动聚合、network；AS_Path 经过的 AS 号越少越优先，上面那条路由因为 AS 号比下面短而被优选。", source="B站视频字幕《H12-821实验讲解 BGP选路》（对应 H12-821 BGP 17%）", url="https://www.bilibili.com/video/BV1YS4y1a7m5/", rpid="—（字幕，无 rpid）", likes=0, date="2023-08-21", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A61", kind="字幕", text="IP组播有三种转发方式：一对一单播、一对多组播、一对所有广播。单播在点到多点场景中源要复制多份，占设备与链路带宽；广播默认不被路由器转发且安全性无法保证；组播源只发一份，只有接收者才收到。", source="B站视频字幕《华为IP组播IGMP PIM协议讲解合集》（对应 H12-821 组播 9%）", url="https://www.bilibili.com/video/BV1L3pTeFEde/", rpid="—（字幕，无 rpid）", likes=0, date="2024-09-05", fresh="需限定", verdict="有理", filt="无"),
    dict(id="A62", kind="字幕", text="在MPLS网络当中，标签操作分压入、交换、弹出：入节点给数据打标签，中间设备交换标签，出节点移除标签。Type3 LSA 由 ABR 产生，用来描述其它区域的路由信息；MED 用于不同自治系统之间的选路。", source="B站视频字幕《HCIP-Datacom考试技术重点讲解》（H12-821 真题逐题，视频发布于 2021）", url="https://www.bilibili.com/video/BV1ZL4y1J7Fy/", rpid="—（字幕，无 rpid）", likes=0, date="2021-12-20", fresh="已过期", verdict="有理", filt="无"),
    dict(id="A63", kind="评论", text="浓烈的上世纪中小学教学视频的风格[doge]", source="B站视频《动画讲解OSPF路由协议》", url="https://www.bilibili.com/video/BV1DSQLBREr2/", rpid="296380820065", likes=4, date="2026-04-16", fresh="当前有效", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A64", kind="评论", text="队长，这种动画讲解哪里还有呢，想看看", source="B站视频《动画讲解OSPF路由协议》", url="https://www.bilibili.com/video/BV1DSQLBREr2/", rpid="312315837344", likes=0, date="2026-08-05", fresh="当前有效", verdict="过滤", filt="自相矛盾或弱相关"),
    dict(id="A65", kind="评论", text="正在准备HCIP的考试，这视频雪中送炭", source="B站视频《HCIP-Datacom考试技术重点讲解》", url="https://www.bilibili.com/video/BV1ZL4y1J7Fy/", rpid="95899143808", likes=2, date="2021-12-21", fresh="已过期", verdict="需限定", filt="无"),
    dict(id="A66", kind="评论", text="更多课程，请看看这里吧 https://b23.tv/mall-bUNCF-zX9IDg2hYe", source="B站视频《831题库BGP部分讲解》", url="https://www.bilibili.com/video/BV1BBpozAEwD/", rpid="276651828256", likes=1, date="2025-09-20", fresh="需限定", verdict="过滤", filt="自相矛盾或弱相关"),
]
E_BY_ID = {x["id"]: x for x in E}

# ---------------------------------------------------------------- 二手结论
C = [
    dict(id="C1", s="HCIP-Datacom 完整认证须通过 H12-821 核心技术加一门专业方向笔试，两门均为 90 分钟机考、600/1000 合格。", v="已定论", f="当前有效", pro=["A08", "A15", "A19"], con=[], fnum=0, boundary="截至 2026-12-09，H12-821 + 一门选考的组合在多个渠道一致；华为人才在线为动态页面，本次静态抓取未能直接核对官方条目，须以官网与 Pearson VUE 预约页为准。若官方科目或版本在此后更新，需重新核验。", cross="视频字幕、培训机构文章、认证机构文章三类独立来源互相印证两门结构；反面未出现。官方页面不可静态读取是主要残余风险，不构成反面证据。", focus=["P1", "P3"]),
    dict(id="C2", s="通用路由交换路线首选 H12-831；园区网、广域网、SD-WAN、网络自动化分别对应 H12-841、H12-851、H12-861、H12-881，而“H12-871”的写法在当前可核对材料中无依据。", v="有边界", f="需限定", pro=["A15", "A08"], con=[], fnum=1, boundary="截至 2026-12-09，选考代码列表来自 SPOTO 2026-10-08 页面；“H12-871”仅见于一篇日期不明的搜索摘要，已按偷换概念过滤。若官网预约系统显示不同代码，以预约系统为准。", cross="SPOTO 与视频字幕一致支持 H12-831 为常见选考；A24 的 H12-871 与其自身表格外的代码冲突，且无可核对日期，判为过滤而非有效反面。", focus=["P3"]),
    dict(id="C3", s="HCIP-Datacom 标示考试费为 300 美元加 180 美元共 480 美元，但第三方折算人民币从约 2800 元到约 4200 元不等，实付金额须以预约结算页为准。", v="争议未决", f="需限定", pro=["A12"], con=["A17", "A22", "A23"], fnum=0, boundary="截至 2026-12-09，美元标示费与人民币折算分属两种口径；汇率、考试券、支付方式均会改变实付。若官方费用调整或汇率大幅波动，本结论需重新核验。", cross="A12 同页给出明确美元分项与合计，来源日期 2026-10-23；A17 同为 SPOTO 但给出约 2800 元，同站不同页存在口径不一致；A22、A23 日期不明且费用更低或更高，降权为需限定。四方接近对半，按争议未决处理，不能作为预算定论。", focus=["P1", "P4"]),
    dict(id="C4", s="H12-821 与选考科目可分别预约、不要求同日完成；科目未通过者重新预约同一考试须间隔至少 7 个自然日，已通过的另一科不因此失效。", v="有边界", f="当前有效", pro=["A13", "A19"], con=[], fnum=0, boundary="截至 2026-12-09，7 天间隔针对未通过科目重考；18 个月规则针对两门取证期限，两者适用对象不同。若 Pearson VUE 预约规则变更，需重新核验。", cross="A13 明确给出 7 个自然日间隔，A19 明确两门无强制先后顺序且须 18 个月内完成。两条约束可同时成立，不构成互相反驳。", focus=["P1"]),
    dict(id="C5", s="HCIP 两门成绩须在通过首门后 18 个月内完成另一门，证书有效期 3 年，到期前可按同方向考试重认证。", v="有边界", f="需限定", pro=["A19", "A26"], con=[], fnum=0, boundary="截至 2026-12-09，18 个月与 3 年有效期均来自第三方机构页面，官方页面本次未静态取到。若华为调整重认证政策，需重新核验。", cross="誉天给出 18 个月完成期限，SPOTO 给出 3 年有效期与重认证路径；两条覆盖不同阶段，互为补充。HCIE 实验的 18 个月与 30 天间隔不适用于 HCIP，已排除混用。", focus=["P1", "P6"]),
    dict(id="C6", s="HCIP-Datacom 当前可核对的大纲为 V1.0（H12-821 与 H12-831 均标注 V1.0），未找到官方 V2.0 大纲；网传“HCIP V2.0 取消高级路由交换”来自 HCIE 权重表，不能外推到 HCIP。", v="有边界", f="需限定", pro=["A49", "A50"], con=["A20", "A21"], fnum=0, boundary="截至 2026-12-09，两科大纲正文均标注 V1.0，来源为授权培训伙伴页面（2026-04-29），官方 SPA 页面静态不可读，版本仍须浏览器登录核对。HCIA V1.0 已于 2026-06-30 下线、HCIE V1.0 计划 2027-03-31/04-01 下线，两者不等于 HCIP 换版。若官网发布 HCIP V2.0 大纲，本结论立即失效。", cross="A49/A50 逐字给出 H12-821 与 H12-831 的 V1.0 章节与占比；A20 明确权重表针对 HCIE 笔试、下线日 2027-03-31，A21 给 2027-04-01 且日期不明已降权。把 HCIE 的“高级路由交换 0%”套到 HCIP 属层级偷换，与 A50 的 8 个模块直接冲突，故只作反例不计入正面支撑。", focus=["P3", "P6"]),
    dict(id="C7", s="没有 HCIA 证书也可直接报考 HCIP，但建议先补齐 HCIA 核心知识；培训机构讲师“HCIA 含金量太低、至少完成 HCIP 才能求职”的说法带招生立场，需降权。", v="有边界", f="需限定", pro=["A14", "A10", "A08"], con=["A09"], fnum=0, boundary="截至 2026-12-09，报考资格与学习建议是两件事：资格无强制前置，知识有实际前置。若官方报考条件变化，需重新核验。", cross="A14 明确不强制 HCIA；A10 与 A08 分别说明求职门槛与 HCIP 内容结构，支持“先学基础再考 HCIP”。A09 来自培训机构招生视频，存在商业动机，只作为立场而非事实。", focus=["P2", "P6"]),
    dict(id="C8", s="在职备考的参考节奏是每天 1–2 小时、持续 2–4 个月、理论与实验 6:4；培训机构的两半月口径对应全职强度，另有在职 2 个月拿证的学员案例，三者是投入强度与基础差异而非结论矛盾。", v="有边界", f="当前有效", pro=["A16", "A07", "A27"], con=[], fnum=0, boundary="截至 2026-12-09，2–4 个月为在职参考，2.5 个月为培训班周期，2 个月为在职学员自述（带招生背景已降权）。若个人基础或每日可投入时间不同，需按比例调整。", cross="A16 给每日时长与总周期，A07 给培训班周期，A27 给在职 2 个月的个案；差异可由每周投入小时数与已有基础解释，均非反面证据。", focus=["P2", "P4"]),
    dict(id="C9", s="实验是 HCIP 备考的必要环节，eNSP 是主流免费模拟器；“理论看得懂但复杂故障束手无策”是常见卡点，安装与虚拟化问题按软件版本、防火墙、虚拟化、内核安全逐项排查。", v="有边界", f="当前有效", pro=["A01", "A02", "A18", "A16", "A28"], con=[], fnum=0, boundary="截至 2026-12-09，eNSP 相关排错经验来自 2024 年评论，操作系统与软件版本可能已变化。若新版模拟器安装流程改变，需重新核验。", cross="A01 是真实故障求助（NAT 命中不了），A02 给出 UP 主排查步骤，A28 是零基础者自述“理论勉强能看懂，实操完全束手无策”，A18 与 A16 分别从错题验证和实验占比支持动手优先；五者构成“痛点—故障—排查—练习设计”的闭环。", focus=["P5", "P2"]),
    dict(id="C10", s="B站网工课程评论区既有实质技术求助，也有大量“111/666/求安装包”引流短句；技术求助只能作为故障案例，不能代表学习路线共识。", v="有边界", f="当前有效", pro=["A01", "A02", "A51", "A52", "A53", "A54"], con=[], fnum=10, boundary="截至 2026-12-09，本次抓取 34 个视频的主楼与子评论共 142 条，其中 10 条纯引流已过滤；样本以课程推广与技术专题视频为主，仍不足以推断评论区整体分布。若继续扩大采集量，需重新核验比例。", cross="A01/A02 是完整的技术求助与回复，A51/A52 指出组播讲解缺抓包，A53/A54 是 QoS 配置层面的疑问与追问，均可支撑具体学习痛点；A03/A04/A06/A32/A33/A34/A35/A36/A63/A64/A66 为纯引流或风格调侃，已按弱相关过滤。样本存在课程推广视频的选择偏差。", focus=["P5", "P6"]),
    dict(id="C11", s="学习顺序应按“基础回顾 → H12-821 核心 → 选考专项 → 综合实验 → 模拟冲刺”推进，题库只用于查漏而非替代理解。", v="已定论", f="当前有效", pro=["A18", "A16", "A11"], con=[], fnum=0, boundary="截至 2026-12-09，该顺序为多家资料的一致建议；若考试大纲模块权重调整，需重新核验。", cross="A11 给出 HCIP 知识点清单（MSTP/OSPF/BGP/路由策略/IPv6/防火墙/WLAN），A16 给出阶段节奏，A18 给出题库使用边界；三者按“学什么—何时学—怎么练”互相衔接。", focus=["P2"]),
    dict(id="C12", s="题库工具已提供章节练习、模拟试卷、考试/练习模式与错题整理，可作为练习载体；但“练完稳了”的宣传与“题库只查漏、不替代理解”的原则冲突，不能据此判断真实掌握程度。", v="有边界", f="需限定", pro=["A29"], con=["A18"], fnum=0, boundary="截至 2026-12-09，题库工具的功能描述来自带引流目的的视频字幕，其“稳过”说法无独立验证；若考试形式或题库命中情况变化，需重新核验。", cross="A29 展示工具有每日一练、章节练习、60 题模拟卷与练习模式看解析，适合做阶段检验；A18 明确题库只用于查漏、错题要回教材或实验验证。两者边界条件是：工具能覆盖题型与解析，但不能覆盖排障能力。", focus=["P2", "P5"]),
    dict(id="C13", s="VUE 考场自 2025 年初起只需携带有效期内的身份证原件，此前要求两个证件，其他规则基本不变。", v="有边界", f="需限定", pro=["A30"], con=[], fnum=0, boundary="截至 2026-12-09，该规则来自 2025-01-26 的评论转述，非官方公告原文；考前须以预约确认信与考点当前要求为准。", cross="A30 明确对比新旧证件要求并给出时间点，属于一手考场反馈；未见官方页面静态可核对文本，故按需限定处理，不作为报名材料清单的唯一依据。", focus=["P1"]),
    dict(id="C14", s="弹幕里的高频疑问集中在“华为还是思科”“IE/笔试难不难”“工资高不高”“是不是数通方向”，自称“大学生”与“社会人”的短弹幕数量接近；但样本高度集中在单个视频，不足以推断受众整体。", v="有边界", f="需限定", pro=["A37", "A38", "A39", "A40", "A41", "A42"], con=[], fnum=2, boundary="截至 2026-12-09，34 个视频共抓到 160 条弹幕，其中 56 条集中在单个 333 集视频，20 个视频无弹幕；身份投票为短弹幕，不能代表全部观众。若扩大高播放量视频样本，需重新核验。", cross="A37 比较华为与思科，A38/A40 关注难度，A39 关注薪资，A42 确认方向，A41 认可讲解清晰度；A43/A44 的身份自称接近 1:1。A46/A47 为引流弹幕已过滤。主要边界是样本偏差而非结论冲突。", focus=["P3", "P4", "P6"]),
    dict(id="C15", s="技术专题视频的教学方式偏重原理讲述，评论反复出现“缺抓包/不知怎么配”的反馈；配套字幕内容与大纲知识点一一对应（OSPF 16%、BGP 17%、组播 9%），适合按大纲章节补理论，但不能替代配置与排障训练。", v="有边界", f="需限定", pro=["A51", "A52", "A53", "A54", "A59", "A60", "A61"], con=["A55"], fnum=0, boundary="截至 2026-12-09，技术专题评论来自 2025–2026 年视频；A62 的 H12-821 真题讲解字幕发布于 2021 年，已按已过期处理、不计入正反比例。若大纲模块权重调整，字幕与章节的对应关系需重新核验。", cross="A51/A52 直接批评组播讲解缺抓包，A53/A54 是 QoS 配置层的具体疑问，与 A28 的“理论懂、实操束手无策”一致；A59/A60/A61 字幕覆盖 OSPF/BGP/组播原理，正好对应 H12-821 大纲三大模块。A55 观众自述的 SDN 理解属于个人类比，需限定，不构成对教学方式的反驳。", focus=["P2", "P5"]),
    dict(id="C16", s="题库类视频评论暴露两个现实问题：考生担心题库改版（“下个月考试，题库改了没”），以及对“题目几乎一模一样”的来源有争议，考生口述为考后回忆带出而非官方泄题；因此练习题只能用于检测，不能当作稳定命中答案。", v="有边界", f="需限定", pro=["A56", "A57"], con=["A58"], fnum=0, boundary="截至 2026-12-09，A56 为 2025-03-06 评论、A57/A58 为 2026 年评论，均为考生自述而非官方声明；题库版本随时可能变化，结论只对当期有效。若官方发布样题或改变题型，需重新核验。", cross="A56 说明考生在意题库时效性，A57 认为题目来自考后回忆、非官方泄露，A58 以反问质疑其来源。三方均为考生立场，无官方证据；按有边界处理，支撑“不背答案、错题回教材或实验验证”的用法。", focus=["P2", "P6"]),
]

# ---------------------------------------------------------------- 三手关注点
F = [
    dict(id="P1", name="报考事务与考试规则", verdict="有边界", summary="H12-821 加一门选考是两门笔试，90 分钟、600/1000 合格。两科可分开约考，但首门通过后 18 个月内须完成另一门；未通过科目重考间隔至少 7 个自然日，证书 3 年有效。考场证件要求据考生反馈已简化为有效期内身份证原件，但须以预约信为准。费用美元口径相对清楚，人民币口径分歧大，按结算页为准。", claims=["C1", "C3", "C4", "C5", "C13"]),
    dict(id="P2", name="学习路线与节奏", verdict="已定论", summary="路线共识是“基础回顾 → 821 核心 → 选考专项 → 综合实验 → 模拟冲刺”。HCIA 不是报考前置但是知识前置；在职按每天 1–2 小时、2–4 个月规划，培训班两半月对应全职强度，也有在职 2 个月的个案（降权）。技术专题视频字幕与大纲模块一一对应，适合按章节补理论。题库工具可做章节与模拟练习，但题目来源与时效有争议，只查漏、不替代理解。", claims=["C7", "C8", "C11", "C12", "C15", "C16"]),
    dict(id="P3", name="方向选择与版本", verdict="有边界", summary="没有明确岗位背景就选 H12-831，通用性最强；园区、广域、SD-WAN、自动化分别有对应选考代码，“H12-871”写法无当前依据。备考按官网现行 V1.0 大纲（H12-821 / H12-831 均有全文），不要套用 HCIE 的 V2.0 权重表；HCIA/HCIE 换版日期不等于 HCIP 换版。弹幕里“华为还是思科”“是不是数通方向”是常见提问，但样本高度集中。", claims=["C1", "C2", "C6", "C14"]),
    dict(id="P4", name="时间与金钱成本", verdict="争议未决", summary="时间成本口径可分全职与在职，按自身每日投入取 2–4 个月较稳妥。金钱成本只有美元标示费一致（300+180=480 美元），人民币折算从约 2800 到 4200 元不等，差额来自汇率、考试券和培训费混入，预算按结算页动态更新。弹幕里“工资挺高的啊”反映薪资预期，但无薪酬数据支撑。", claims=["C3", "C8", "C14"]),
    dict(id="P5", name="实验环境与工具链", verdict="有边界", summary="eNSP 能覆盖绝大多数 HCIP 路由交换实验，是真学而非背题的关键；“理论懂但故障不会排”是普遍痛点，技术专题视频下反复出现“缺抓包、不知怎么配”的反馈。安装阶段的虚拟化、防火墙、系统版本是实际卡点，按逐项排查处理。题库工具可做练习载体，但不能替代排障训练；B站评论区引流短句多，不能当路线依据。", claims=["C9", "C10", "C11", "C12", "C15"]),
    dict(id="P6", name="证书价值与风险", verdict="有边界", summary="HCIP 的价值在“通用入门凭证”，不保证涨薪；HCIA 含金量偏低是培训机构立场而非官方结论。主要风险是版本口径混淆、费用口径不一致与题库时效：HCIP 现行大纲 V1.0、换版消息多来自 HCIE，费用按结算页、证书 3 年内重认证，三项都需定期复核；题库题目来源靠考生回忆口述，随时可能改版，不能当稳定答案。弹幕对“难不难、工资高不高”的关注只能反映预期，不能当薪酬证据。", claims=["C5", "C6", "C7", "C10", "C14", "C16"]),
]

FILTER_TYPES = ["归因错误", "偷换概念", "攻击实现而非机制", "自相矛盾或弱相关"]
COUNTED = {"有理", "需限定"}  # 无理条目也可计入分母，但本次为 0


def esc(s):
    return html.escape(str(s), quote=True)


def ccount(c, key):
    """结论的引用条数：过滤与纯已过期不计入。"""
    n = 0
    for eid in c[key]:
        e = E_BY_ID[eid]
        if e["verdict"] == "过滤" or e["fresh"] == "已过期":
            continue
        n += 1
    return n


pro_total = sum(ccount(c, "pro") for c in C)
con_total = sum(ccount(c, "con") for c in C)
verdict_count = Counter(e["verdict"] for e in E)
fresh_count = Counter(e["fresh"] for e in E)
filter_count = Counter(e["filt"] for e in E if e["verdict"] == "过滤")
judgeable = len(E) - verdict_count["过滤"]
reasoned = sum(1 for e in E if e["verdict"] == "有理")
limited = sum(1 for e in E if e["verdict"] == "需限定")
unreasoned = sum(1 for e in E if e["verdict"] == "无理")

assert reasoned + limited + unreasoned == judgeable
assert sum(fresh_count.values()) == len(E)
assert sum(filter_count.get(t, 0) for t in FILTER_TYPES) == verdict_count["过滤"]


def ev_html(eid):
    e = E_BY_ID[eid]
    cls = "filtered" if e["verdict"] == "过滤" else e["verdict"]
    rid_label = "弹幕ID(dmid)" if e["kind"] == "弹幕" else "rpid"
    rid_val = e["rpid"].replace("dmid:", "") if e["kind"] == "弹幕" else e["rpid"]
    return f"""<details class="ev">
<summary><span class="eid">{esc(e['id'])}</span><span class="meta">{esc(e['kind'])} · {esc(e['date'])} · 赞 {e['likes']} · {esc(e['fresh'])}</span><span class="tag {cls}">{esc(e['verdict'])}</span></summary>
<div class="body">
<blockquote>{esc(e['text'])}</blockquote>
<div class="kv"><span>出处：<a href="{esc(e['url'])}" target="_blank" rel="noopener">{esc(e['source'])}</a></span><span>赞数：{e['likes']}</span><span>来源日期：{esc(e['date'])}</span><span>{rid_label}：{esc(rid_val)}</span><span>时效：{esc(e['fresh'])}</span><span>过滤：{esc(e['filt'])}</span></div>
</div></details>"""


def claim_html(cid, focus_ctx=None):
    c = next(x for x in C if x["id"] == cid)
    pro, con = ccount(c, "pro"), ccount(c, "con")
    pro_html = "".join(ev_html(x) for x in c["pro"]) or "<p class='none'>无有效正面原文</p>"
    con_html = "".join(ev_html(x) for x in c["con"]) or "<p class='none'>无有效反面原文</p>"
    filtered_note = f"过滤 {c['fnum']} 条" + ("（四类计数见总账）" if c["fnum"] else "")
    if focus_ctx:
        others = [x for x in c["focus"] if x != focus_ctx]
        sup = f"主关注点：{esc(focus_ctx)}" + ("；亦支撑：" + "、".join(esc(x) for x in others) if others else "")
    else:
        sup = "支撑关注点：" + "、".join(esc(x) for x in c["focus"])
    return f"""<details class="claim">
<summary><span class="cid">{esc(c['id'])}</span><span class="stmt">{esc(c['s'])}</span><span class="tag {esc(c['v'])}">{esc(c['v'])}</span><span class="tagf">{esc(c['f'])}</span><span class="ratio">正 {pro} : 反 {con}</span></summary>
<div class="body">
<p><b>判定 / 时效：</b>{esc(c['v'])} / {esc(c['f'])}　<b>比例：</b>正 {pro} : 反 {con}（按引用条数，过滤与纯已过期不计）　<b>过滤标注：</b>{esc(filtered_note)}</p>
<p><b>边界句：</b>{esc(c['boundary'])}</p>
<p><b>交叉验证：</b>{esc(c['cross'])}</p>
<p><b>引用关系：</b>{sup}</p>
<h4>正面逐字原文（{pro}）</h4>{pro_html}
<h4>反面逐字原文（{con}）</h4>{con_html}
</div></details>"""


def focus_html(f):
    claims = "".join(claim_html(cid, f["id"]) for cid in f["claims"])
    return f"""<details class="focus">
<summary><span class="fid">{esc(f['id'])}</span><span class="fname">{esc(f['name'])}</span><span class="tag {esc(f['verdict'])}">{esc(f['verdict'])}</span><span class="cnt">支撑 {len(f['claims'])} 条结论</span></summary>
<div class="body">
<p class="summary">{esc(f['summary'])}</p>
<h4>支撑的第二手结论（点击展开边界与正反原文）</h4>
{claims}
</div></details>"""


ledger = f"""<div class="ledger">
<h2>全局总账（不随关注点筛选变化）</h2>
<div class="grid">
<div class="cell"><b>{len(E)}</b><span>抓取一手语料</span></div>
<div class="cell"><b>{judgeable}</b><span>可判定主张</span></div>
<div class="cell"><b>{reasoned}</b><span>有理</span></div>
<div class="cell"><b>{limited}</b><span>需限定</span></div>
<div class="cell"><b>{unreasoned}</b><span>无理</span></div>
<div class="cell"><b>{verdict_count['过滤']}</b><span>过滤</span></div>
</div>
<p class="line">抓取 {len(E)} 条 → 可判定主张 {judgeable} 条 → 有理 {reasoned} / 需限定 {limited} / 无理 {unreasoned} / 过滤 {verdict_count['过滤']}</p>
<p class="line"><b>过滤四类：</b>归因错误 {filter_count.get('归因错误', 0)} · 偷换概念 {filter_count.get('偷换概念', 0)} · 攻击实现而非机制 {filter_count.get('攻击实现而非机制', 0)} · 自相矛盾或弱相关 {filter_count.get('自相矛盾或弱相关', 0)}</p>
<p class="line"><b>时效分桶：</b>当前有效 {fresh_count['当前有效']} / 需限定 {fresh_count['需限定']} / 已过期 {fresh_count['已过期']} / 日期不明 {fresh_count['日期不明']} = {sum(fresh_count.values())}（等于台账条目数）</p>
<p class="line"><b>正反比例（引用条数）：</b>成立 {pro_total} : 不成立 {con_total}</p>
</div>"""

all_evidence = "".join(ev_html(e["id"]) for e in E)

html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HCIP 数通学习路线 · 三层加工链调研汇报</title>
<style>
:root{{--bg:#f7f8fa;--card:#fff;--ink:#1f2329;--sub:#646a73;--line:#e5e6eb;--blue:#1664ff;--red:#d92e20;--amber:#b26b00;--green:#0a8f4a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding:24px 16px 64px}}
h1{{font-size:26px;margin:0 0 8px}}h2{{font-size:18px;margin:0 0 12px}}h4{{font-size:14px;margin:18px 0 8px;color:var(--sub)}}
.anchors{{background:#eef3ff;border:1px solid #d6e2ff;border-radius:10px;padding:10px 14px;font-size:13px;color:#24406e;margin-bottom:16px}}
.toolbar{{display:flex;gap:8px;margin-bottom:14px;flex-wrap:wrap}}
button{{border:1px solid var(--line);background:#fff;border-radius:6px;padding:6px 12px;cursor:pointer;font-size:13px;color:var(--ink)}}
button:hover{{border-color:var(--blue);color:var(--blue)}}
.ledger{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;margin-bottom:18px}}
.grid{{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-bottom:12px}}
.cell{{background:var(--bg);border-radius:8px;padding:10px;text-align:center}}.cell b{{display:block;font-size:20px;color:var(--blue)}}.cell span{{font-size:12px;color:var(--sub)}}
.line{{margin:6px 0;font-size:13px;color:var(--sub)}}
details{{background:var(--card);border:1px solid var(--line);border-radius:8px;margin:8px 0}}
summary{{cursor:pointer;padding:12px 14px;display:flex;gap:10px;align-items:flex-start;flex-wrap:wrap;list-style:none}}
summary::-webkit-details-marker{{display:none}}summary:hover{{background:#f5f7fa}}
.fid,.cid,.eid{{font:600 12px/22px ui-monospace,SFMono-Regular,Menlo,monospace;color:#fff;background:var(--blue);border-radius:4px;padding:0 6px;white-space:nowrap}}
.eid{{background:#8a94a6}}.fname{{font-weight:600;flex:1;min-width:180px}}.stmt{{flex:1;min-width:240px}}
.tag{{font-size:12px;border-radius:4px;padding:1px 7px;white-space:nowrap;background:#e8f3ff;color:#0b5cad}}
.tag.已定论,.tag.有理{{background:#e6f7ee;color:var(--green)}}.tag.有边界,.tag.需限定{{background:#fff3e0;color:var(--amber)}}
.tag.争议未决{{background:#fdeceb;color:var(--red)}}.tag.过滤{{background:#f2f3f5;color:#8a94a6}}
.tagf,.ratio,.cnt,.meta{{font-size:12px;color:var(--sub);white-space:nowrap}}
.ratio{{color:var(--blue);font-weight:600}}.body{{padding:0 14px 14px;border-top:1px solid var(--line)}}
.summary{{background:#f5f8ff;border-left:3px solid var(--blue);padding:10px 12px;margin:12px 0}}
blockquote{{margin:8px 0;padding:10px 12px;background:var(--bg);border-left:3px solid #c9cdd4;white-space:pre-wrap;font-size:14px}}
.kv{{display:flex;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--sub)}}a{{color:var(--blue)}}
.none{{color:#8a94a6;font-size:13px;font-style:italic}}
details.ev{{margin:6px 0}}details.ev summary{{padding:8px 10px}}details.claim{{margin:8px 0}}
.note{{font-size:12px;color:var(--sub);margin-top:18px;border-top:1px solid var(--line);padding-top:12px}}
@media(max-width:640px){{.grid{{grid-template-columns:repeat(3,1fr)}}h1{{font-size:21px}}summary{{gap:6px}}.meta{{white-space:normal}}}}
</style></head><body><div class="wrap">
<h1>HCIP 数通学习路线 · 三层加工链调研汇报</h1>
<div class="anchors">时间锚点：截至 {ANCHOR}；抓取日期：{CRAWL}<br>口径：所有引用均带来源日期；日期不明降权；过期来源仅作历史背景，不支撑当前结论。</div>
<div class="toolbar"><button onclick="setAll(true)">展开全部</button><button onclick="setAll(false)">折叠全部</button><button onclick="setFocus(true)">展开关注点</button></div>
{ledger}
<h2>第一层 · 关注点综合（点击展开第二层结论，再展开正反原文）</h2>
{''.join(focus_html(f) for f in F)}
<h2>附：全部第一手语料（{len(E)} 条，逐字原文可抽查）</h2>
<p class="line">评论保留 rpid；弹幕保留 dmid 与视频内出现时间；字幕与网页无 rpid/dmid 已显式标注，不伪造。弹幕赞数由抽样接口补采，全量 XML 接口不返回赞数。</p>
{all_evidence}
<p class="note">比例口径：正 / 反按引用条数统计，不按百分比；判为有理或需限定且时效非纯“已过期”的引用计入，被过滤条目与纯已过期条目不计入分子分母（标注“作为历史背景”保留者除外）。判定三级：已定论＝反面≈0；有边界＝正面胜但需限定；争议未决≈1:1。时效三级：当前有效 / 需限定 / 已过期。三层加工关系：第一手原文 → 逐条判定为独立第二手结论（不合并）→ 按关注点再综合为第三手，同一结论可支撑多个关注点并标“亦支撑”。官方入口为动态页面，本次未能静态核对，所有费用与科目结论均以华为人才在线及 Pearson VUE 预约页为准。</p>
</div><script>
function setAll(v){{document.querySelectorAll('details').forEach(function(d){{d.open=v}})}}
function setFocus(v){{document.querySelectorAll('details.focus').forEach(function(d){{d.open=v}})}}
</script></body></html>"""

OUT.write_text(html_doc, encoding="utf-8")
print(f"written {OUT}")
print(f"E={len(E)} judgeable={judgeable} reasoned={reasoned} limited={limited} unreasoned={unreasoned} filtered={verdict_count['过滤']}")
print(f"fresh={dict(fresh_count)} filters={dict(filter_count)} pro={pro_total} con={con_total}")
