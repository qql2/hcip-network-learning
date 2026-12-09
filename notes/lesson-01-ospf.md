# 第 1 课 · OSPF 核心知识（H12-821，占分 16%）

时间锚点：截至 2026-12-09。依据：`docs/exam-syllabus-h12-821.md` 的 OSPF 章节树 + B站 OSPF 动画讲解字幕（A59）。命令以华为 VRP 为准，考试版本 V1.0。

目标：学完能独立回答「邻居怎么建起来、路由怎么算出来、特殊区域差在哪、汇总配在哪」，并完成末尾 12 道自测题。

---

## 1. OSPF 是什么（先建立心智模型）

链路状态 IGP，用 SPF（最短路径优先）算法算路由。和 RIP（距离矢量，跳数）的本质差别：**每台路由器都掌握全区域的拓扑地图**，而不是只听邻居说「往我这走几跳」。

类比（来自字幕 A59）：RIP 像传话游戏，一跳一跳传，只知道最近的人；OSPF 像给每个节点一张「活地图」，谁都知道整网长什么样。

三个必记概念：

| 概念 | 含义 | 易错点 |
| --- | --- | --- |
| Router ID | 路由器的唯一标识，32 位，形如 IP 但不是 IP 地址 | 手工配置优先于自动选举；一旦选定，改了要重启进程才生效 |
| Area | 区域，骨干 Area 0 + 非骨干区域 | 非骨干区域必须直连骨干；非骨干之间不能直接交换路由 |
| Cost | 开销 = 参考带宽 / 接口带宽，默认参考带宽 100 Mbps | 百兆口 cost=1，千兆口也算 1（都取整为 1）——所以要调 `bandwidth-reference` |

一句话流程：**建邻居 → 同步 LSDB → 跑 SPF → 进路由表**。

---

## 2. OSPF 工作过程（7 状态机，高频考点）

邻居建立的状态迁移：

```
Down → Init → 2-Way → ExStart → Exchange → Loading → Full
```

| 状态 | 发生了什么 | 关键词 |
| --- | --- | --- |
| Down | 还没收到 Hello | 初始 |
| Init | 收到对方 Hello，但里面没自己的 Router ID | 单向 |
| 2-Way | 收到 Hello 里有自己的 Router ID，**双向通信建立**；此时选举 DR/BDR | 双向、DR 选举 |
| ExStart | 协商主从（Router ID 大者为主），确定 DD 报文序列号 | 主从协商 |
| Exchange | 交换 DD（链路状态摘要，相当于「书单」） | DD 摘要 |
| Loading | 发 LSR 请求缺的 LSA，对方用 LSU 发详细内容，LSACK 确认 | LSR/LSU/LSACK |
| Full | LSDB 同步完成，邻接关系建立 | 邻接 |

**邻居 vs 邻接**（字幕 A59 用「普通朋友 vs 好朋友」类比）：

- 邻居（Neighbor）：2-Way，只交互 Hello，知道对方在。
- 邻接（Adjacency）：Full，交换 LSA，LSDB 一致。
- 在 MA（多点访问）网络上：**DRothers 之间只到 2-Way，只有 DR/BDR 与 DRothers 才到 Full**。这是常考陷阱。

四种网络类型的 Hello/Dead 定时器（秒）：

| 网络类型 | Hello | Dead | 是否选 DR |
| --- | --- | --- | --- |
| Broadcast（广播） | 10 | 40 | 是 |
| NBMA（非广播多点访问） | 30 | 120 | 是 |
| P2P（点对点） | 10 | 40 | 否 |
| P2MP | 30 | 120 | 否 |

DR/BDR 选举规则：

1. 接口 `ospf dr-priority`，默认 1；**设为 0 则不参与选举**。
2. 优先级高者胜；相同则 Router ID 大者胜。
3. **非抢占**：DR/BDR 一旦选出，后来更高优先级的路由器不会抢。改优先级后要 `reset ospf process` 才重选。

邻居建立不成功的排查清单（考试常结合拓扑问「为什么卡在 ExStart」）：

- 区域号不一致 / 网络类型不一致 / Hello-Dead 定时器不一致
- 掩码不一致（Broadcast 网络）
- 认证类型或密码不一致
- Router ID 冲突
- 接口被 `silent-interface`（静默口不发 Hello）

---

## 3. 六类 LSA（必背，贯穿所有计算题）

| 类型 | 名称 | 谁产生 | 泛洪范围 | 作用 |
| --- | --- | --- | --- | --- |
| Type 1 | Router LSA | 每台路由器 | 本区域内 | 描述直连链路、接口 cost、邻居 |
| Type 2 | Network LSA | DR | 本区域内 | 描述 MA 网络上接入了哪些路由器 |
| Type 3 | Network Summary LSA | ABR | 区域间 | 描述到达其他区域网段的路由 |
| Type 4 | ASBR Summary LSA | ABR | 区域间 | 告诉别的区域「ASBR 在哪、怎么到它」 |
| Type 5 | AS External LSA | ASBR | 整个 AS（除特殊区域） | 描述引入的外部路由 |
| Type 7 | NSSA External LSA | NSSA 区域的 ASBR | 本 NSSA 区域 | NSSA 内引入外部路由，出区域时由 ABR 转 Type 5 |

记忆法：

- **1、2 管区域内；3、4 管区域间；5、7 管外部**。
- ABR（区域边界路由器）连骨干 + 非骨干，产 3、4 类；ASBR（自治系统边界路由器）引入外部路由，产 5、7 类。一台路由器可以既是 ABR 又是 ASBR。

Look at LSDB 的命令：`display ospf lsdb`，看具体一条：`display ospf lsdb router 1.1.1.1`。

---

## 4. 路由计算（三种场景，占分核心）

### 4.1 区域内路由（Intra-Area）

只用 Type 1、2。每台路由器以自己为根跑 SPF，算出到区域内每个节点的最短路径树，得出最优路由。cost 累加路径上所有出接口的 cost。

（字幕 A59：SPF 算法得出一棵以自己为根的树，沿树知道到各节点最优路径。）

### 4.2 区域间路由（Inter-Area）

靠 Type 3。ABR 把一个区域的路由以 Type 3 通告给其他区域。

路由 cost = **本路由器到 ABR 的 cost + ABR 通告的 Type 3 开销**。

防环规则：非骨干区域之间不能直接传 Type 3，必须经骨干 Area 0。这是 Area 0 必须存在且所有非骨干直连它的原因。

### 4.3 外部路由（External）

ASBR 引入外部路由，产 Type 5（普通区域）或 Type 7（NSSA 区域），其他路由器靠 Type 4 找到 ASBR。

外部路由有两种开销类型（考试爱考）：

| 类型 | 计算方式 | 命令 |
| --- | --- | --- |
| Type 1（外部开销类型1） | 总 cost = 到 ASBR 的内部 cost + 外部 cost | `import-route static type 1` |
| Type 2（外部开销类型2，默认） | 总 cost = 外部 cost，**不累加内部 cost** | `import-route static`（默认 type 2） |

多选路判断：Type 1 永远优于 Type 2（同前缀时）。

---

## 5. 四种特殊区域（对比题必考）

| 区域类型 | 允许的 LSA | 默认路由 | 典型用途 |
| --- | --- | --- | --- |
| Stub | 1、2、3 + ABR 注入默认路由 | 有（3 类默认） | 末梢区域，不接收外部路由 |
| Totally Stub | 1、2 + 默认路由（连 3 类明细都不要） | 有 | 更小的末梢区域，路由表最精简 |
| NSSA | 1、2、3、7（可引入外部，产 7 类） | 通常无（可配） | 末梢区域但需要引入外部路由 |
| Totally NSSA | 1、2、7 + 默认路由 | 有（7 类默认） | 又要引入外部、又要路由表精简 |

关键差异一句话：

- **Stub 不能引入外部路由**（不能有 ASBR），想引入就得用 NSSA。
- **Totally 系列连 3 类区域间明细都过滤**，只留一条默认路由。
- Type 7 只在 NSSA 内存在，出 NSSA 时被 ABR 转成 Type 5 继续泛洪。

配置（在 ABR 的区域视图下）：

```
ospf 1
 area 1
  stub                    # Stub
  stub no-summary         # Totally Stub（只在 ABR 配 no-summary）
 area 2
  nssa                    # NSSA
  nssa no-summary         # Totally NSSA
```

注意：Stub/NSSA 配置必须在区域内所有路由器一致，否则邻居建不起来（区域类型不匹配）。

---

## 6. 路由汇总（配错位置是常见失分点）

| 汇总类型 | 在哪配 | 命令 | 作用 |
| --- | --- | --- | --- |
| 区域间汇总 | ABR 上（对区域内学到的路由汇总后发往其他区域） | `abr-summary 10.1.0.0 255.255.0.0` | 减少 Type 3 数量 |
| 外部路由汇总 | ASBR 上（对引入的外部路由汇总） | `asbr-summary 172.16.0.0 255.255.0.0` | 减少 Type 5/7 数量 |

要点：

- `abr-summary` 在 ABR 的**区域视图**下配，汇总的是该区域内路由。
- 汇总会产生一条指向 Null0 的黑洞路由防环。
- `not-advertise` 参数可让汇总路由不通告（用于过滤特定范围）。

---

## 7. VRP 基础配置模板（背下来）

```
sysname R1
#
interface GigabitEthernet0/0/0
 ip address 10.0.12.1 255.255.255.0
#
ospf 1 router-id 1.1.1.1
 area 0
  network 10.0.12.0 0.0.0.255
#
```

常用查看/排错命令：

```
display ospf peer              # 看邻居状态（必须到 Full）
display ospf routing           # 看 OSPF 路由表
display ospf lsdb              # 看链路状态数据库
display ospf interface         # 看接口网络类型、cost、DR/BDR
display ospf error             # 看错误统计
reset ospf process             # 重置进程（改 Router ID/优先级后）
```

调优命令：

```
ospf 1
 bandwidth-reference 10000     # 改参考带宽（所有路由器要一致）
 silent-interface GigabitEthernet0/0/1
 import-route static type 1    # 引入静态路由，外部开销类型1
 area 0
  authentication-mode md5 1 cipher Huawei@123
```

---

## 8. 易错点清单（考前扫一遍）

1. Router ID 不是 IP 地址，是 32 位标识；改了要重置进程。
2. Broadcast 网络 DRothers 之间是 2-Way，不是 Full；P2P 不选 DR。
3. DR/BDR 选举非抢占；优先级 0 = 不参与。
4. ExStart 卡住 → 通常是 MTU 不一致或主从协商问题；2-Way 卡住 → 检查区域/定时器/认证/掩码/Router ID。
5. Type 3 由 ABR 产生，Type 4 也由 ABR 产生（指向 ASBR），别混。
6. Type 5 泛洪整个 AS，Type 7 只在 NSSA 内，出区域转 Type 5。
7. 外部开销 Type 1 累加内部 cost，Type 2 不累加；Type 1 优先于 Type 2。
8. Totally Stub / Totally NSSA 只在 ABR 配 `no-summary`，区域内其他路由器只配 `stub`/`nssa`。
9. `abr-summary` 在 ABR 配，`asbr-summary` 在 ASBR 配，位置不能反。
10. 非骨干区域必须直连 Area 0；区域间路由不能绕过骨干直接传。

---

## 9. 自测题（先做，答案在后面）

1. OSPF 邻居从 Init 到 2-Way 的标志是什么？
2. DR/BDR 选举中，优先级相同看什么？选举是否抢占？
3. 在 Broadcast 网络中，两台 DRother 之间的邻居状态最终停在哪个状态？
4. Type 3 和 Type 4 LSA 分别由谁产生、作用是什么？
5. ASBR 在普通区域产生哪类 LSA？在 NSSA 区域产生哪类？
6. 外部路由开销类型 Type 1 和 Type 2 的区别？哪个更优先？
7. Stub 区域能不能引入外部路由？想引入应该用什么区域？
8. Totally Stub 相比 Stub 过滤掉了哪类 LSA？
9. 区域间汇总命令是什么？在哪种路由器上配？
10. 邻居卡在 ExStart，最可能的两类原因？
11. 为什么非骨干区域必须直连 Area 0？
12. `bandwidth-reference` 改了之后，接口 cost 怎么变（带宽不变时）？

<details>
<summary>点开看答案</summary>

1. 收到的 Hello 报文中包含自己的 Router ID（双向通信建立）。
2. 看 Router ID，大者胜；非抢占。
3. 2-Way（DRother 之间不建邻接）。
4. 都由 ABR 产生。Type 3 描述到其他区域网段的路由；Type 4 描述到 ASBR 的路由。
5. 普通区域产 Type 5；NSSA 产 Type 7（出 NSSA 时 ABR 转 Type 5）。
6. Type 1 总 cost = 到 ASBR 内部 cost + 外部 cost；Type 2 只算外部 cost，不累加内部。Type 1 优先。
7. 不能（Stub 不允许 ASBR）。用 NSSA 或 Totally NSSA。
8. 过滤掉 Type 3（区域间明细），只保留一条默认路由。
9. `abr-summary`；在 ABR 上配。
10. MTU 不一致、主从协商/DD 序列号问题（也可能 Hello/Dead、区域、认证不一致，但 ExStart 典型是 MTU）。
11. 防环：区域间路由必须经骨干传递，避免区域间环路。
12. cost = 参考带宽 / 接口带宽（取整，最小 1）。参考带宽调大，同一接口的 cost 变小（除非仍取整为 1）。

</details>

---

## 10. 本课在考试里的位置

- 大纲占比 16%，与 BGP（17%）同为 H12-821 最大两块。
- 常见考法：给拓扑问邻居状态、问 LSA 类型与产生者、算区域间/外部路由 cost、选特殊区域、判断汇总配置位置。
- 本课字幕佐证：A59（动画讲解 OSPF，2026-04-15）逐字覆盖动态路由分类、邻居/邻接、LSDB 同步四报文、DR/BDR、区域划分；评论 A51/A52「缺抓包讲解」提示本课原理需配合实验验证（暂不做实验，按用户要求先学理论）。

**下一课**：BGP 核心知识（17%）—— 路径属性、选路规则、路由反射器。BGP 选路题直接对应已采的 A60（H12-821 实验讲解 BGP 选路字幕）与 A62（真题字幕，已过期仅作历史参考）。
