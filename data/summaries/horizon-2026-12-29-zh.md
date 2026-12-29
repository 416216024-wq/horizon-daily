# Horizon 每日速递 - 2026-12-29

> 从 34 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [Linux man-pages 项目因缺乏资金停止维护](#item-tech-news-1) ⭐️ 8.0/10
2. [Ansible 官方 Galaxy 仓库遭入侵，需核查已下载集合](#item-tech-news-2) ⭐️ 8.0/10
3. [中国首部人工智能法草案提请全国人大常委会初次审议](#item-tech-news-3) ⭐️ 8.0/10
4. [Cacti 严重漏洞：特定 nginx 配置下可免登录创建管理员](#item-tech-news-4) ⭐️ 7.0/10
5. [OpenAI 称 Codex Cloud 可在 iPhone 上构建并预览 iOS 应用](#item-tech-news-5) ⭐️ 7.0/10

**科技博客**
1. [vLLM-Omni 首日支持 MAGI-2：MoE 扩散模型推理优化](#item-tech-blog-1) ⭐️ 7.0/10
2. [vime v0.4.0：跨硬件平台的高性能可靠 RL 训练](#item-tech-blog-2) ⭐️ 7.0/10

**财经新闻**
1. [从 AI 押注到石油冲击：2026 年市场动荡的六张图](#item-finance-news-1) ⭐️ 8.0/10
2. [美国国防部将长鑫存储移出“中国军事企业”名单](#item-finance-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Linux man-pages 项目因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 8.0/10

Linux man-pages 项目已因缺乏资金而停止维护。该项目提供 Linux 系统调用、库函数和配置文件等的手册页，是内核与系统开发者日常查阅的文档来源。此次变化意味着这些手册页将不再有持续的维护者，但现有页面仍可继续使用。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** man 页是 Unix 及类 Unix 系统中常见的软件文档形式，Linux man-pages 项目则汇集了 Linux 内核与 C 库相关的手册页，并以 HTML 形式在线提供。据社区评论，该项目在 2004 年至 2021 年间由 Michael Kerrisk 维护，此后由继任者接手，如今继任者也已停止维护。

**「影响」** 依赖这些手册页的内核与系统开发者将失去一个持续更新的权威文档来源，后续接口变更可能无法及时反映在手册页中。

**「社区讨论」** 有评论者认为，文档工程岗位受 AI 冲击最严重，许多同行被裁员后难以找到工作，并指出企业裁掉文档工程师后，文档质量由谁负责成为问题。另有评论者强调，自己虽然大量使用模型写代码，但不会让模型撰写供人阅读或作为设计依据的文档，因为这类内容需要人工定义和反复迭代。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Man_page">man page - Wikipedia</a></li>
<li><a href="https://news.ycombinator.com/item?id=51093501">Linux man - pages are no longer maintained due to lack of funding</a></li>
<li><a href="https://man7.org/linux/man-pages/">Linux man pages online</a></li>

</ul>
</details>

**标签**: `#linux`, `#open-source`, `#documentation`, `#maintenance`, `#funding`

---

<a id="item-tech-news-2"></a>
### [Ansible 官方 Galaxy 仓库遭入侵，需核查已下载集合](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible 官方 Galaxy 仓库遭到入侵，攻击始于 12 月 7 日。自该日起直接从 Galaxy 或经由镜像、缓存下载过集合的组织，应核查所安装集合的完整性，并审计安装内容。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** 据 Lava 披露，攻击者利用一个零日漏洞入侵了 Ansible Galaxy 的生产基础设施，使恶意更新可能通过受信任的集合在仓库中分发。

**「影响与应对」** 受影响组织应使用原始构建时保存的文件校验已下载集合的完整性，因为重新下载只能反映 Galaxy 当前提供的内容；若保存了归档文件，应将其 SHA-256 校验和与批准发布时记录的校验和进行比对。

**「社区讨论」** 有评论者认为包管理器仓库目前风险最高，并建议将暴露的服务收敛到 VPN 之后；另有评论者表示，其此前关于如何检查已安装集合、角色及其来源的说明已失效，因此将相同内容转发到了 Ansible 论坛。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>

</ul>
</details>

**标签**: `#supply-chain-security`, `#ansible`, `#package-registries`, `#incident-response`, `#open-source`

---

<a id="item-tech-news-3"></a>
### [中国首部人工智能法草案提请全国人大常委会初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

《中华人民共和国人工智能法（草案）》于 12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议。草案共 6 章 81 条，从人工智能发展、治理和国际合作等方面作出规定，并为各行业应用发展预留制度空间。草案要求建立人工智能协调机制，构建覆盖全生命周期的安全风险防治体系，并建立分级分类治理机制和动态适应的监管体系，同时对不履行安全义务、导致安全风险或严重后果等行为明确了法律责任。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 这是中国首部人工智能法草案进入立法审议程序，此前相关治理主要依托部门规章和规范性文件。草案此次以 6 章 81 条的框架，将发展、治理与国际合作一并纳入法律层面，并明确分级分类和动态监管思路。

**「影响」** 草案为各行业应用发展预留制度空间，同时要求企业建立覆盖全生命周期的安全风险防治体系并承担相应法律责任；具体义务和合规要求仍需待草案全文及后续审议明确。

**标签**: `#AI regulation`, `#China`, `#AI governance`, `#policy`, `#risk management`

---

<a id="item-tech-news-4"></a>
### [Cacti 严重漏洞：特定 nginx 配置下可免登录创建管理员](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 7.0/10

Cacti 网络监控工具被曝存在严重漏洞：当 nginx 未先检查文件是否存在就将请求交给 PHP-FPM 时，攻击者无需登录即可创建永久管理员账户。公告将 1.2.0 至 1.2.31 列为受影响版本，评分为 9.8，目前尚无修复版本，概念验证代码已公开。研究人员在实验室复现了该问题，并指出三种配置可阻止攻击；目前没有确认的攻击事件，也没有 CVE 编号，该问题以 GHSA-qpc4-4j9q-wc9g 跟踪。

telegram · zaihuapd · 12月28日 13:57

**「背景」** 该漏洞与 nginx 向 PHP-FPM 传递请求的方式有关：如果 nginx 在转发前不验证目标 PHP 文件是否存在，请求可能被交给 PHP-FPM 处理不存在的路径。GitHub 于 2026 年 12 月 27 日发布了 GHSA-qpc4-4j9q-wc9g 公告，公开报道称该问题与 11 月 27 日报告的另一起 Cacti 漏洞相互独立。

**「影响与缓解」** 使用受影响版本且采用上述 nginx/PHP-FPM 配置的 Cacti 部署面临未授权管理员账户被创建的风险。建议限制访问、为 PHP 位置添加文件存在检查或设置 cgi.fix\_pathinfo=0，并审查现有账户与 SNMP 字符串。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html">Critical Cacti Flaw Lets Attackers Create Admin Accounts Without...</a></li>
<li><a href="https://1275.ru/vulnerability/oshibka-cacti-za-nginx-dayot-sozdat-administratora-bez-vhoda_66702">Ошибка Cacti за nginx даёт создать администратора без входа</a></li>

</ul>
</details>

**标签**: `#security`, `#vulnerability`, `#cacti`, `#nginx`, `#php-fpm`

---

<a id="item-tech-news-5"></a>
### [OpenAI 称 Codex Cloud 可在 iPhone 上构建并预览 iOS 应用](https://x.com/OpenAIDevs/status/2137619257206976604) ⭐️ 7.0/10

OpenAI Developers 于 12 月 28 日表示，用户现在可以在 iPhone 上通过 Codex Cloud 构建并预览 iOS 应用，无需配置 Xcode。用户在桌面端或移动端描述想做的 iOS 应用后，可在对话旁看到实时预览并随时迭代。演示中，输入“给 iOS 游戏加上后空翻”后，模型修改了 Tricks.swift 并新增 Flip 按钮，可在半空中点按。该消息来自一条简短的社交媒体帖子，未提供性能数据、可用范围或独立验证。

telegram · zaihuapd · 12月29日 02:35

**「背景」** 此前在 iPhone 上开发 iOS 应用通常需要配置 Xcode 等开发环境，而 Codex Cloud 的新能力让用户直接用自然语言描述应用并查看预览。据 9to5Mac 报道，用户可在桌面端或移动端描述 iOS 应用，在对话旁交互式预览并迭代，无需 Xcode 设置。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/">Codex Cloud lets you preview iPhone apps without a Mac</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#iOS development`, `#Codex Cloud`, `#developer tooling`, `#mobile development`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM-Omni 首日支持 MAGI-2：MoE 扩散模型推理优化](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 7.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** Sand.ai 的 MAGI-2 是一个 482B 参数的扩散 Transformer，可同时生成视频与立体声音频；其 36 个 MoE 层包含 463.86B 路由专家参数，单次前向仍激活约 26.72B 参数。vLLM-Omni 团队在八张 B300 上以同一段十秒咖啡馆提示词，比较了路由专家的不同精度与执行路径，试图回答大 MoE 扩散模型如何在显存、通信和延迟之间取舍。

**「方案」** 作者按路由头切分专家：八路 Ulysses 下每个 worker 持有两个路由头及其 512 个专家，先做一次 all-to-all 把序列送到专家所在 worker，本地完成 top-8 选择与加权求和，再用第二次 all-to-all 返回结果，使每个 token 每方向只传 16 个 512 维向量。FlashInfer 将同一专家的 token 行分组以复用权重，并在 FP32 中累加。实测中，路由专家从 BF16 换成 NVFP4 后，八卡峰值显存从 173.42 GiB 降至 89.41 GiB（降幅 48.4%），生成时间从 113.36 秒变为 111.58 秒；但作者明确提醒每种配置只计时一次，不能把 1.78 秒当作可复现加速，且 NVFP4 相对原生 BF16 的 RGB 平均绝对误差为 7.23（0–255 标度），音频与口型未评分。注意力侧，Sol-Attn 以 64 token 为块，对视频块用块摘要近似、对音频/文本/参考块保持稠密，在 93,795 token 的合成输入上相对 FlashAttention-2 取得约 3.55×（RTX PRO 6000）和 3.31×（RTX 5090）的算子级加速，但随机输入下相对 L2 差异达 0.762 与 0.730。卸载方面，H100 上 Sol-Attn 缩短计算后反而使 4 秒片段的 4,096 次预取中有 256 次（6.25%）未及时完成，服务器时间仍从 62.16 秒降至 39.81 秒；B200 上把常驻层从 8 增至 22 虽使每步权重流量减少 43.6%，40 层耗时仅少 16.9 ms（0.9%），初始拷贝却多出 608.7 ms。端到端离线测试中，八卡 B300 的中位延迟从 131.12 秒降至 120.57 秒（8.0%），四卡从 306.87 秒降至 246.03 秒（19.8%），但作者指出四卡与八卡的解码布局和权重放置不同，不能把差异单独归因于 GPU 数量翻倍。

**「启示」** 作者的核心结论是：对 MAGI-2 这类超大 MoE 扩散模型，按路由头切分专家配合低精度路由专家能大幅压缩显存，而真正的端到端收益取决于注意力加速、预取重叠与层常驻策略是否匹配；同时，量化与稀疏注意力都会改变输出，且单次计时和混杂的硬件对比不足以支撑可复现的性能承诺。

**标签**: `#MoE inference`, `#diffusion models`, `#quantization`, `#GPU memory optimization`, `#distributed inference`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0：跨硬件平台的高性能可靠 RL 训练](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 7.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 在强化学习训练中，rollout 生成与策略更新需要持续同步权重，随着模型和推理集群规模扩大，权重同步、请求调度和长序列重算逐渐成为端到端瓶颈；同时训练与推理之间的概率不一致、任务中断后的恢复也影响训练可靠性。vime v0.4.0 针对这些问题，在 vLLM 集成、异步 rollout、在线投机解码和一致性工具上做了系统性改进。

**「方案」** 在分布式全异步 rollout 方面，vime 将请求调度、打分和样本过滤分散到多个 Ray 节点，由全局调度器从各节点收集的样本组动态组装训练批次，使调度能力随集群扩展；配合 PipelineRL，权重同步时暂停解码并保留请求状态与 KV cache，避免长响应在恢复后重算前缀。作者在 2×16 NPU 上运行 GRPO（全局 batch 256、响应上限 16K token），Qwen3.5-35B-A3B 的平均响应约 14.6K token，单步 rollout 时间从 451.65 s 降至 383.24 s（−15.15%），端到端吞吐从 5,576 提升到 6,648 token/s（+19.22%）。权重更新方面，vime 接入 vLLM 原生 Weight Transfer 框架，用 HTTP API 协调暂停/恢复、参数元数据和版本追踪，底层传输引擎负责张量搬运；在分离部署中，Megatron worker 首次同步时保存本地权重分片快照，之后逐位比较并只发送变化的值与索引，由 rollout 引擎原地应用。Qwen3-30B-A3B 上，稀疏 NCCL 将每次更新的平均载荷从 56.87 GiB 降到 0.38 GiB（−99.33%，含索引），在双方均关闭打包的情况下平均同步时间从 31.63 s 降到 12.58 s（−60.2%），且与同一步的完整 checkpoint 验证得到相同的 token 序列、逐 token 对数概率和结束原因；作者也指出当前仍使用未打包传输，打包多个稀疏更新是后续方向。在线投机解码支持在 CUDA 和 Ascend NPU 上在线训练 DSpark 与 EAGLE3 草稿模型，草稿模型复用 Actor 的计算资源，在 Actor 旧对数概率计算阶段收集中间特征并用独立优化器训练，每个发布步将草稿权重快照直接发送给运行中的 vLLM 引擎而无需重启。Qwen3-30B-A3B 在 8×GPU 上跑 30 轮 GRPO（k=3）时，标准解码平均 rollout 为 93.1 s（总步长 178.3 s），DSpark 降至 46.0 s（2.02×）、EAGLE3 降至 51.0 s（1.83×），端到端步长分别降至 147.0 s（1.21×）和 157.8 s（1.13×）；DSpark 的平均接受长度和接受率（3.00、66.6%）高于 EAGLE3（2.59、53.1%），而 EAGLE3 在训练后期提升更明显。冻结草稿与在线更新的对比（Qwen3-4B、4×NPU）显示，在线草稿的接受指标随训练上升而冻结草稿下降，两者差距在首尾五轮间从 0.11 扩大到 0.25 token、从 3.7 扩大到 8.3 个百分点。可靠性方面，Weight Checker 在首次同步前记录引擎端逐参数校验和并将目标权重清零，同步后重新计算比对，测试中定位到不匹配参数并阻止了错误权重下的采样；Trace Replay 固定记录的输入输出序列，在相同前缀下比较对数概率以定位首次分歧，流式与非流式回放均复现了原始逐 token 对数概率；Score Centering 利用 rollout 记录的候选 token 概率减小策略梯度漂移，并可与截断重要性采样（TIS）配合。此外，vime 支持请求级中止与恢复、故障 rollout 引擎的隔离重启，以及同集群恢复时复用已保存样本与分数、回滚 checkpoint 时恢复数据游标并丢弃后续结果；硬件上新增 Ascend NPU 原生支持（覆盖 dense、MoE 和多模态模型，支持共置与分离部署），并改进 AMD ROCm 的 CI、镜像构建及共置部署中的 IPC 与 NIXL 加载问题。

**「启示」** 作者的核心结论是：把权重同步、rollout 调度和草稿模型训练都做成在线、增量且可验证的机制，可以在不牺牲训练正确性的前提下显著压缩 RL 训练循环的开销，而稀疏同步与一致性工具的思路并不局限于 vime 本身。

**标签**: `#reinforcement-learning`, `#distributed-training`, `#weight-synchronization`, `#speculative-decoding`, `#vllm`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [从 AI 押注到石油冲击：2026 年市场动荡的六张图](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

CNBC 回顾 2026 年市场：标普 500 指数从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，随后在 11 月回调；美联储在 9 月和 12 月两次加息，将基准利率区间上调至 4.00%–4.25%。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 2026 年 2 月底爆发的伊朗战争扰乱了霍尔木兹海峡的能源运输，CNBC 分析显示该海峡航运量较战前下降近 96%，美国汽油价格从 2 月底的每加仑 2.98 美元升至 3 月底的 3.98 美元，圣诞前夜回落至 3.35 美元，仍比一年前高 50 美分。

**「影响」** 高盛汇总的共识估计显示，亚马逊、Meta、Alphabet、微软和甲骨文 2026 年合计资本支出预计为 8,000 亿美元，2027 年将达 1.2 万亿美元，投资者对 AI 支出与估值的担忧已反映在甲骨文股价年内下跌逾 38%等表现上。

**标签**: `#equities`, `#monetary policy`, `#oil and energy`, `#artificial intelligence`, `#cryptocurrency`

---

<a id="item-finance-news-2"></a>
### [美国国防部将长鑫存储移出“中国军事企业”名单](https://public-inspection.federalregister.gov/2026-26493.pdf) ⭐️ 7.0/10

美国国防部副部长决定将长鑫存储（CXMT）从 1260H 条款规定的“中国军事企业”名单中移除，相关通知将于 12 月 29 日刊登在《联邦公报》。国防部称此举是为遵循哥伦比亚特区联邦巡回上诉法院 8 月 18 日在禾赛科技诉国防部一案中的判决，并指出这不妨碍其以其他或补充理由将长鑫存储重新列入名单。

telegram · zaihuapd · 12月29日 01:50

**「背景」** 该名单上一次公布是在 6 月 10 日；据外部报道，名单用于标识被认为与中国军方有关联的中国企业，并限制美国企业与名单内公司的业务往来。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://finance.yahoo.com/markets/article/micron-sk-hynix-slide-as-us-removes-major-chinese-chipmaker-from-military-companies-list-160509261.html">Micron, SK Hynix slide as US removes major Chinese chipmaker from...</a></li>

</ul>
</details>

**标签**: `#semiconductors`, `#US-China policy`, `#defense regulation`, `#CXMT`, `#export controls`

---

