---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: "zh"
---

{% raw %}
> 从 34 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [Ansible 官方 Galaxy 仓库遭入侵，需核查近期下载内容](#item-tech-news-1) ⭐️ 8.0/10
2. [Linux man-pages 项目因缺乏资金停止维护](#item-tech-news-2) ⭐️ 8.0/10
3. [中国首部人工智能法草案提请人大初次审议](#item-tech-news-3) ⭐️ 8.0/10
4. [OpenAI 称 Codex Cloud 可在 iPhone 上直接构建并预览 iOS 应用](#item-tech-news-4) ⭐️ 7.0/10

**科技博客**
1. [MAGI-2 在 vLLM-Omni 上的首日支持](#item-tech-blog-1) ⭐️ 7.0/10
2. [vime v0.4.0：跨硬件平台的高性能可靠 RL 训练](#item-tech-blog-2) ⭐️ 7.0/10

**财经新闻**
1. [从 AI 押注到石油冲击：2026 年市场动荡的六张图](#item-finance-news-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Ansible 官方 Galaxy 仓库遭入侵，需核查近期下载内容](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible 官方 Galaxy 仓库发生安全入侵，攻击者可能通过受信任的 collection 分发恶意更新。安全公司 Lava 发现该事件并于同日向 Red Hat 报告，Galaxy 此后一直处于离线状态。自 12 月 7 日以来直接或经由镜像、缓存下载过 collection 的用户，应验证其完整性并审计已安装的 role 和 collection。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是团队下载共享 Ansible 自动化代码的公共仓库。据 Lava 披露，此次入侵利用了维护者此前未知的关键零日漏洞，攻击者借此上传了可在 Galaxy 服务器上运行并窃取凭据的 collection。Ansible 社区领导层已确认该事件并启动事件响应程序。

**「影响与应对」** 受影响范围不限于手动下载：CI/CD 流水线、内部制品仓库以及第三方镜像或代理自动拉取的 collection 同样需要排查。组织应识别自 12 月 7 日起从 Galaxy 获取的所有 collection，并核查其来源与完整性。

**「社区讨论」** 有评论者认为，在生成式 AI 普及后，软件包仓库正成为风险最高的环节，并建议将自托管服务收敛到 VPN 之后以缩小暴露面。另有用户指出，此前关于如何查看已安装 collection 和 role 的版本、路径、来源与日期的说明已失效，并在 Ansible 论坛重新发布了相关内容。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>
<li><a href="https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html">Hackers Breached Ansible Galaxy and Planted Code Targeting Users...</a></li>
<li><a href="https://news.ycombinator.com/item?id=51079983">Ansible Galaxy down over 24 hours, no ETA for recovery | Hacker News</a></li>

</ul>
</details>

**标签**: `#supply-chain-security`, `#ansible`, `#open-source`, `#security-incident`, `#devops`

---

<a id="item-tech-news-2"></a>
### [Linux man-pages 项目因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 8.0/10

Linux man-pages 项目因缺乏资金而不再维护。该项目是 Linux 系统调用、库函数和配置文件等手册页的主要上游来源，其停止维护意味着这些文档将不再有持续的更新与维护。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** 据社区评论，Michael Kerrisk 在 2004 年至 2021 年间维护该项目，此后先后由继任者接手，如今继任者也已停止维护。man7.org 上的 Linux man-pages 页面提供该项目手册页的 HTML 渲染版本，并汇集了其他自由软件项目的部分页面。

**「影响」** 依赖这些手册页的开发者、发行版和文档站点将失去上游更新来源，需要自行承担后续维护或寻找替代文档。

**「社区讨论」** 有评论者认为技术写作岗位受 AI 冲击最严重，并指出营利性公司裁减文档工程师后，关键文档的可持续性成为问题；也有人强调自己不会让 AI 撰写供人阅读或作为设计依据的文档。另有评论者回忆 Michael Kerrisk 的贡献，称其交接和继任者停止维护都是巨大损失。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51093501">Linux man - pages are no longer maintained due to lack of funding</a></li>
<li><a href="https://man7.org/linux/man-pages/">Linux man pages online</a></li>

</ul>
</details>

**标签**: `#linux`, `#open-source`, `#documentation`, `#funding`, `#maintenance`

---

<a id="item-tech-news-3"></a>
### [中国首部人工智能法草案提请人大初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

《中华人民共和国人工智能法（草案）》12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议。草案共 6 章 81 条，从人工智能发展、治理和国际合作等方面作出规定，并为各行业应用发展预留制度空间。草案要求建立人工智能协调机制，构建覆盖全生命周期的安全风险防治体系，建立分级分类治理机制和动态适应的监管体系，并对不履行安全义务、导致安全风险或严重后果等行为明确法律责任。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 该草案是中国首部人工智能法，目前处于初次审议阶段，尚未通过。草案明确统筹发展和安全，在设定安全义务与法律责任的同时，为各行业应用发展预留制度空间。

**「影响」** 草案若获通过，人工智能开发者和部署者将面临覆盖全生命周期的安全风险防治义务，以及分级分类治理和动态适应监管要求；不履行安全义务、导致安全风险或严重后果的行为将被追究法律责任。由于草案仍处初次审议阶段，具体条款和适用范围尚待后续审议确定。

**标签**: `#AI regulation`, `#China policy`, `#AI governance`, `#legislation`, `#AI safety`

---

<a id="item-tech-news-4"></a>
### [OpenAI 称 Codex Cloud 可在 iPhone 上直接构建并预览 iOS 应用](https://x.com/OpenAIDevs/status/2137619257206976604) ⭐️ 7.0/10

OpenAI Developers 于 12 月 28 日宣布，用户现在可以在 iPhone 上通过 Codex Cloud 构建并预览 iOS 应用，无需配置 Xcode。用户在桌面端或移动端描述想做的 iOS 应用后，即可在对话旁看到实时预览并随时迭代。演示中，输入“给 iOS 游戏加上后空翻”后，模型修改了 Tricks.swift 并新增 Flip 按钮，可在半空中点按。该消息来自一条简短的社交媒体公告，未提供可用性范围、系统要求或独立验证结果。

telegram · zaihuapd · 12月29日 02:35

**「背景」** 此前在 iPhone 上开发 iOS 应用通常需要 Xcode 或 Mac 环境，而 Codex Cloud 的新能力让用户用自然语言描述应用即可获得可交互的预览。据 9to5Mac 报道，该功能支持在 iPhone 和 iPad 上预览应用，且无需 Mac。

**「影响」** 对没有 Mac 或未配置 Xcode 的开发者而言，这提供了一条在手机上直接迭代 iOS 应用的路径；但公告未说明该能力是否覆盖完整构建、签名或上架流程，实际可用范围仍需确认。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/">Codex Cloud lets you preview iPhone apps without a Mac</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#iOS development`, `#Codex Cloud`, `#mobile development`, `#OpenAI`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [MAGI-2 在 vLLM-Omni 上的首日支持](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 7.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** MAGI-2 是 Sand.ai 的 482B 参数扩散 Transformer，可同时生成视频与立体声音频；其 36 个 MoE 层共含 463.86B 路由专家参数，单次前向仍激活约 26.72B 参数。vLLM-Omni 团队在八张 B300 上以同一段十秒咖啡馆提示词，比较了路由专家的不同实现与精度配置。

**「方案」** 作者按路由头切分专家：八路 Ulysses 下每个 worker 持有两个头及其 512 个专家，先做一次 all-to-all 把完整序列送到各头，再在本地完成 top-8 路由与加权求和，最后用第二次 all-to-all 把结果送回原 token 分片，因此每次交换的负载仅为每头每 token 一个 512 维向量。FlashInfer 将同一专家的 token 行分组以复用权重，并把 gate/up 投影与 clamped SwiGLU 融合；在 B300 上，路由专家从 BF16 改为 NVFP4 后，峰值显存由 173.42 GiB 降至 89.41 GiB（降幅 48.4%），生成时间从 113.36 秒变为 111.58 秒，但作者只测了一次，不认为这 1.78 秒可复现，且 NVFP4 相对原生 BF16 的 RGB 平均绝对误差升至 7.23（0–255 尺度），音频与口型未评分。注意力侧，Sol-Attn 以 64 token 为块，对视频块用块均值/和近似，而含音频、文本或参考 token 的块保持双向稠密；在 93,795 token 的合成输入上，RTX PRO 6000 与 RTX 5090 分别获得 3.55× 与 3.31× 加速，但 B300 视频基准仍用稠密注意力。作者还报告了 H100 上预取与计算重叠的诊断（四秒片段中 6.25% 的拷贝未按时完成，服务时间从 62.16 秒降至 39.81 秒）、B200 上 22 层常驻相对 8 层每步少传 43.6% 字节但 40 层耗时仅少 0.9%，以及 B300 离线生成在八卡上从 131.12 秒降至 120.57 秒、四卡上从 306.87 秒降至 246.03 秒，并说明四卡与八卡对比因布局变化而无法单独归因于 GPU 数量。

**「启示」** 作者的核心结论是：对 MAGI-2 这类超大 MoE 扩散模型，按路由头切分专家并配合低精度路由专家与稀疏注意力，能显著降低显存与通信开销，但精度、输出一致性和加速收益必须结合具体配置与测量条件谨慎解读。

**标签**: `#MoE inference`, `#diffusion models`, `#distributed systems`, `#quantization`, `#GPU performance`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0：跨硬件平台的高性能可靠 RL 训练](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 7.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 在异步强化学习训练中，推理集群扩大后，单个 worker 调度请求和处理结果会成为瓶颈；同时，每次策略更新后的权重同步、长序列在权重更新期间被中断导致的重复计算，以及训练端与 rollout 端概率不一致，都会拖慢训练并增加排障难度。

**「方案」** vime v0.4.0 将请求调度、打分和样本过滤分散到多个 Ray 节点，由全局调度器从各节点收集的样本组中动态组装训练批次；配合 PipelineRL 在权重同步时暂停解码并保留请求状态与 KV cache，避免恢复后重算前缀。作者在 2×16 NPU 上运行 GRPO（全局 batch 256、响应上限 16K），Qwen3.5-35B-A3B 的平均响应约 14.6K token，单步 rollout 时间从 451.65 秒降至 383.24 秒（−15.15%），端到端吞吐从 5,576 提升到 6,648 token/s（+19.22%）。权重更新方面，vime 接入 vLLM 原生 Weight Transfer 框架，将更新协调与张量传输解耦；稀疏 delta 同步在首次同步时保存各 Megatron worker 的权重分片快照，之后逐位比较并只发送变化的值和索引，由 rollout 引擎原地应用。在 Qwen3-30B-A3B 上，平均每次更新载荷从 56.87 GiB 降至 0.38 GiB（−99.33%，含索引），关闭打包时平均同步时间从 31.63 秒降至 12.58 秒（−60.2%），且与完整 checkpoint 产生相同的 token 序列、逐 token 概率和结束原因；作者指出当前仍使用未打包传输，打包多个稀疏更新可能进一步降低开销。在线投机解码支持在 CUDA 和 Ascend NPU 上在线训练 DSpark 与 EAGLE3 草稿模型，复用 Actor 计算资源并在旧 logprob 阶段收集中间特征，按发布步将草稿权重快照直接送入运行中的 vLLM 引擎。在 8×GPU、Qwen3-30B-A3B、30 轮 GRPO 的测试中，DSpark（k=3）将平均 rollout 时间从 93.1 秒降至 46.0 秒（2.02×），端到端步时从 178.3 秒降至 147.0 秒（1.21×）；EAGLE3 分别为 51.0 秒（1.83×）和 157.8 秒（1.13×）。可靠性方面，Weight Checker 在首次同步前记录参数校验和并将目标权重清零，再于同步后比对以发现漏传参数；Trace Replay 固定输入输出序列，在相同前缀下比较 logprob 以定位首次分歧；Score Centering 利用 rollout 记录的候选 token 概率减轻策略梯度漂移。此外，请求级中止与恢复、rollout 引擎隔离重启、训练恢复与 checkpoint 回滚，以及原生 Ascend NPU 支持和 AMD ROCm 改进，共同扩展了跨硬件平台的统一训练流程。

**「启示」** 作者认为，通过分布式异步 rollout、稀疏 delta 权重同步和在线投机解码，可以在不牺牲训练一致性的前提下显著缩短 RL 训练步时；而校验和验证、轨迹回放等一致性工具，则是让这些优化在长时训练中可诊断、可恢复的关键。

**标签**: `#reinforcement-learning`, `#distributed-training`, `#speculative-decoding`, `#weight-synchronization`, `#vllm`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [从 AI 押注到石油冲击：2026 年市场动荡的六张图](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 7.0/10

CNBC 回顾 2026 年市场：标普 500 指数从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，随后在 11 月回调；伊朗战争导致霍尔木兹海峡航运量较战前下降近 96%，美国汽油价格从 2 月底的每加仑 2.98 美元升至 3 月底的 3.98 美元；美联储在 9 月和 12 月两次加息，将基准利率区间上调至 4.00%至 4.25%。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 2026 年 2 月底爆发的伊朗战争扰乱了全球能源运输要道，推高油价并重新引发通胀担忧；美联储在通胀持续高于 2%目标的情况下，于 5 月由凯文·沃什接任主席后转向收紧货币政策，并在 9 月实施了自 2023 年以来的首次加息。

**「影响」** 截至平安夜，美国汽油价格回落至每加仑 3.35 美元，但仍比一年前高出 50 美分，意味着驾车家庭在年末仍面临更高的加油成本。

**标签**: `#S&P 500`, `#artificial intelligence`, `#oil and energy`, `#Federal Reserve`, `#monetary policy`

---
{% endraw %}
