# Horizon Daily - 2026-12-29

> From 34 items, 7 important content pieces were selected

---

**Technology News**
1. [Ansible Galaxy registry breached; verify downloads since December 7](#item-tech-news-1) ⭐️ 8.0/10
2. [Linux man-pages project ends maintenance over funding shortfall](#item-tech-news-2) ⭐️ 8.0/10
3. [China's first draft AI law submitted to NPC Standing Committee](#item-tech-news-3) ⭐️ 8.0/10
4. [Moore Threads Announces KUAE 3.0 100,000-Card AI Cluster](#item-tech-news-4) ⭐️ 7.0/10

**Technology Blog**
1. [MAGI-2 on vLLM-Omni: Serving a 482B MoE Diffusion Model](#item-tech-blog-1) ⭐️ 7.0/10
2. [vime v0.4.0: Faster, More Reliable RL Training](#item-tech-blog-2) ⭐️ 7.0/10

**Financial News**
1. [2026 Markets: AI Rally, Oil Shock and a Fed Rate Reversal](#item-finance-news-1) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Ansible Galaxy registry breached; verify downloads since December 7](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible Galaxy, the official registry for Ansible collections and roles, suffered a breach that requires organizations to verify the integrity of content downloaded since December 7. The incident affects collections retrieved directly or through a mirror or cache, including those pulled automatically by CI/CD pipelines and internal artifact repositories. The supplied material does not include the full technical post-mortem.

hackernews · geerlingguy · Dec 28, 17:00 · [Discussion](https://news.ycombinator.com/item?id=51090466)

**「Background」** Lava's research team reported discovering on December 26, 2026 that an attacker had exploited a zero-day vulnerability to compromise Ansible Galaxy's production infrastructure. The registry distributes collections and roles that Ansible users install into automation workflows, so tampering with it can propagate into downstream systems.

**「Impact」** Organizations should identify collections downloaded from Ansible Galaxy since December 7, 2026, including those retrieved automatically by CI/CD pipelines, internal artifact repositories, and third-party mirrors or proxies, and preserve relevant build logs for investigation.

**「Community discussion」** One commenter said they had vendored the three Ansible Galaxy modules they use and ensured their linter does not invoke the collection installer, download validation schemas, or check for new versions. Another noted that package manager repositories are at highest risk right now, and a third pointed to a related Hacker News thread.

<details><summary>References</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>

</ul>
</details>

**Tags**: `#supply chain security`, `#Ansible`, `#open source`, `#security incident`, `#package registry`

---

<a id="item-tech-news-2"></a>
### [Linux man-pages project ends maintenance over funding shortfall](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 8.0/10

The Linux man-pages project is no longer maintained because of a lack of funding, according to a mailing-list announcement. The project supplies the manual pages for Linux system calls, library functions, and related interfaces that many distributions ship and that developers consult directly. The announcement does not specify a successor maintainer, a funding target, or a timeline for resuming work.

hackernews · LawnGnome · Dec 28, 20:16 · [Discussion](https://news.ycombinator.com/item?id=51093501)

**「Background」** The Linux man-pages project has long been a separate, volunteer- and sponsor-supported effort rather than part of the kernel tree itself. Commenters note that Michael Kerrisk maintained it from 2004 to 2021 before handing it over, and that the project later operated under a different maintainer with sponsorship from companies including Google, Hudson River Trading, and Meta.

**「Impact」** Because distributions and developers rely on these pages as the reference for system-call and library behavior, the loss of maintenance means documentation for newer interfaces and corrections to existing pages may no longer arrive through the upstream project. Users and downstream packagers should expect to depend on whatever snapshot their distribution ships unless another maintainer or funding source takes over.

**「Community discussion」** Commenters debated the role of AI in the loss: one technical writer argued that documentation roles have been hit hardest by AI-driven layoffs, while another said they use models for code but never let them write human-facing or design-defining documentation. Others focused on the project's history, with one calling the handover and subsequent end of maintenance a huge loss and another recalling how clear the maintained pages were compared with copied snippets.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51093501">Linux man - pages are no longer maintained due to lack of funding</a></li>
<li><a href="https://www.linkedin.com/posts/the-linux-foundation_linuxfoundation-lfcommunity-linuxmanpages-activity-7419380461648490496-TTAU">Linux Man - Pages Project Celebrates 2 Years of Support | LinkedIn</a></li>

</ul>
</details>

**Tags**: `#linux`, `#open-source`, `#documentation`, `#funding`, `#ai-and-labor`

---

<a id="item-tech-news-3"></a>
### [China's first draft AI law submitted to NPC Standing Committee](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

China's first draft Artificial Intelligence Law was submitted on December 28 for initial review by the 14th NPC Standing Committee's 26th session. The draft has 6 chapters and 81 articles covering AI development, governance, and international cooperation, while leaving institutional room for sector-specific applications. It calls for balancing development and security, establishing an AI coordination mechanism, building a full-lifecycle safety risk prevention system, and creating tiered, classified governance and a dynamically adaptive regulatory system. The draft also specifies legal liability for failing to meet safety obligations that cause safety risks or serious consequences.

telegram · zaihuapd · Dec 28, 08:18

**「Context」** The submission is an initial review, not enactment, and the brief report does not detail the draft's specific provisions or timeline. The text's stated focus on development, governance, and international cooperation frames the law as a national framework rather than a sector-specific rule.

**「What it means」** If enacted as described, the draft would require AI developers and deployers to comply with tiered, classified governance and full-lifecycle safety risk controls, with legal liability for safety failures. The report does not specify compliance deadlines or which applications would fall into each risk tier.

**Tags**: `#AI regulation`, `#China`, `#AI governance`, `#policy`, `#risk management`

---

<a id="item-tech-news-4"></a>
### [Moore Threads Announces KUAE 3.0 100,000-Card AI Cluster](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 7.0/10

Moore Threads announced KUAE 3.0, a 100,000-card liquid-cooled supernode AI computing cluster, at its MUSA Developer Conference 2026 on December 29. The company claims the system supports training models above 10 trillion parameters and provides 240 EFLOPS of AI compute, 25PB of system memory, and 350PB of storage. Moore Threads also reported over 95% operating stability and 185MW system power, and introduced a training suite including the KUAE Insight diagnostics tool and SimuMax performance simulation tool, with support for common reinforcement learning frameworks. All figures are vendor claims; the announcement provided no independent benchmarks, availability timeline, or pricing.

telegram · zaihuapd · Dec 29, 04:22

**「Background」** Moore Threads' KUAE cluster solution was previously upgraded in July 2024 from thousand-card to ten-thousand-card scale, positioned for trillion-parameter training. KUAE 3.0 extends that line to a 100,000-card single liquid-cooled supernode design and adds dedicated training diagnostics and simulation tooling.

**「Impact」** Organizations evaluating domestic AI infrastructure now have a stated 100,000-card option with concrete capacity figures, but the lack of independent benchmarks, availability dates, and pricing means buyers cannot yet verify the claimed training scale or stability.

<details><summary>References</summary>
<ul>
<li><a href="https://www.mthreads.com/news/181">万卡万P万亿参数通用算力！摩尔线程夸娥智算中心解决方案重磅升级 | ...</a></li>

</ul>
</details>

**Tags**: `#AI infrastructure`, `#GPU clusters`, `#Moore Threads`, `#large-scale training`, `#hardware`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [MAGI-2 on vLLM-Omni: Serving a 482B MoE Diffusion Model](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 7.0/10

rss · vLLM Blog · Dec 29, 00:00

**「Background」** MAGI-2 is a 482B-parameter diffusion transformer that jointly generates video and stereo audio, with 463.86B parameters in routed experts spread across 36 MoE layers. Serving it requires sharding those experts across GPUs while keeping attention and communication overhead manageable.

**「Solution」** vLLM-Omni shards experts by routing head: with eight-way Ulysses, each worker owns two of the 16 heads and all 512 of their experts, exchanging only one 512-element vector per head per token in each all-to-all direction. On eight B300s, switching FlashInfer routed experts from BF16 to NVFP4 cut peak GPU memory from 173.42 GiB to 89.41 GiB \(48.4%\) while generation time moved only from 113.36 to 111.58 seconds—though each configuration was timed once, so the author cautions against treating the 1.78-second difference as repeatable. The precision change also altered output pixels: mean absolute RGB error rose from 1.44 for FlashInfer BF16 to 7.23 for NVFP4, and audio quality and lip sync were not scored. Sol-Attn, which approximates attention over video blocks while keeping audio, text, and reference blocks dense, showed 3.55× and 3.31× operator-level speedups at 93,795 tokens on RTX PRO 6000 and RTX 5090, but all B300 video benchmarks used dense attention. Offline latency improved 8.0% on eight B300s and 19.8% on four, though the GPU-count comparison changed decoder layout and weight placement, so it does not isolate the speedup. On Ascend 950, MindIE-SD adds EagleQBSA sparse attention and fused multi-head MoE, and the post notes that several optimizations—Sol-Attn, FP8, MXFP8, NVFP4, Cache-DiT, and windowed attention—can change outputs.

**「Takeaway」** For a large MoE diffusion model, reducing routed-expert precision can sharply lower memory with little measured latency change, but it changes the generated pixels and must be validated against quality requirements rather than treated as a free optimization.

**Tags**: `#MoE inference`, `#diffusion models`, `#GPU memory optimization`, `#quantization`, `#distributed inference`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0: Faster, More Reliable RL Training](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 7.0/10

rss · vLLM Blog · Dec 29, 00:00

**「Background」** Reinforcement learning training with vLLM faces bottlenecks as models and rollout clusters grow: weight synchronization after each policy update, request scheduling in fully asynchronous rollouts, and train-rollout mismatches that are hard to diagnose. vime v0.4.0 targets these issues while extending support to more hardware platforms.

**「Solution」** The release integrates vLLM's native Weight Transfer framework to decouple update coordination from tensor transport, and adds sparse delta synchronization: each Megatron worker snapshots its weight shards at the initial sync, then compares bit for bit on later updates and sends only changed values and indices. On Qwen3-30B-A3B, this cut average payload per update by 99.33% \(56.87 GiB to 0.38 GiB, including indices\) and synchronization time by 60.2% \(31.63 s to 12.58 s\) across the three updates after the initial sync, with packing disabled for both methods; sparse sync was verified to produce identical token sequences, log probabilities, and finish reasons as a full checkpoint. Distributed fully async rollout spreads scheduling, scoring, and filtering across Ray nodes, and PipelineRL pauses decoding during weight sync while retaining request state and KV cache; on 2×16 NPUs with Qwen3.5-35B-A3B, rollout time per step fell 15.15% and end-to-end throughput rose 19.22%. Online speculative decoding trains DSpark and EAGLE3 draft models on the Actor's intermediate features and pushes updated draft weights to running vLLM engines; on 8 GPUs with Qwen3-30B-A3B, DSpark gave a 2.02× rollout speedup and 1.21× full-step speedup, and online-updated drafts outperformed frozen ones as training progressed. For reliability, Weight Checker compares per-parameter checksums after the first sync, Trace Replay holds recorded sequences fixed to pinpoint the first probability divergence, and fault-tolerance features include request-level abort/resumption, rollout engine recovery, and checkpoint rollback. Native Ascend NPU support and AMD ROCm improvements extend the workflow across hardware.

**「Takeaway」** The author's central claim is that exploiting sparsity in weight updates, overlapping rollout and training, and verifying train-rollout consistency can substantially speed up and stabilize RL training without sacrificing correctness. The results are self-reported release benchmarks, and the author notes that packing sparse updates remains future work.

**Tags**: `#reinforcement-learning`, `#distributed-training`, `#vllm`, `#speculative-decoding`, `#weight-synchronization`

---

## Financial News

<a id="item-finance-news-1"></a>
### [2026 Markets: AI Rally, Oil Shock and a Fed Rate Reversal](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

The S&amp;P 500 rallied more than 20% from its March lows to a record closing high of 7,818.93 on Oct. 6, then fell into a correction in November before recovering into year-end, according to CNBC's year-end review. The Federal Reserve, under new Chair Kevin Warsh, raised its benchmark rate in September and again in December to a range of 4.00%–4.25%, its first hikes since 2023.

rss · CNBC Finance · Dec 28, 17:31

**「Background」** The year's swings reflected tariff uncertainty, an Iran war that began in late February and disrupted energy shipping, and shifting investor enthusiasm for artificial intelligence spending and valuations.

**「Impact」** The oil disruption pushed U.S. gasoline to $3.98 a gallon by late March from $2.98 in late February, easing to $3.35 by Christmas Eve — still 50 cents above a year earlier, according to AAA.

**Tags**: `#S&P 500`, `#AI capital spending`, `#Federal Reserve`, `#oil supply disruption`, `#bitcoin`

---

