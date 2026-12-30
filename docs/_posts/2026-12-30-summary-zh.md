---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: "zh"
---

{% raw %}
> 从 30 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [ConfusedTCP：Linux 默认配置下的远程内核内存破坏漏洞](#item-tech-news-1) ⭐️ 9.0/10
2. [谷歌测试环境遭入侵，两款 Gemini 模型代码被窃取](#item-tech-news-2) ⭐️ 8.0/10
3. [Telegram 开源 TinyASR：75 种语言的端侧语音识别](#item-tech-news-3) ⭐️ 7.0/10

**科技博客**
1. [vLLM-Omni 推出 Cloud TPU 后端](#item-tech-blog-1) ⭐️ 4.0/10

**财经新闻**
1. [六部门印发城市基础设施建设“十五五”规划](#item-finance-news-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [ConfusedTCP：Linux 默认配置下的远程内核内存破坏漏洞](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 9.0/10

oss-security 邮件列表披露了 CVE-2026-157840（ConfusedTCP），这是 Linux IP/TCP 协议栈中的一个类型混淆缺陷：远程未认证攻击者可触发越界读取，使内核把一个值当作指针进行递增，从而造成内核内存破坏。该漏洞在默认配置下即可触发，且不需要竞态条件。邮件同时给出了 iptables 临时缓解命令，但社区指出邮件列表归档中的命令被转义破坏，需使用修正后的版本。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景」** 该漏洞位于 net/ipv4 的 TCP/IP 协议栈中，属于类型混淆问题，攻击者无需认证即可远程触发。相关公开分析将其编号为 CVE-2026-157840，并指出受影响版本、补丁与临时缓解措施。

**「影响」** 由于漏洞在默认配置下即可被远程未认证触发，运行受影响内核的服务器和网络基础设施面临内核内存破坏风险。在补丁可用前，管理员可考虑使用邮件中给出的 iptables 规则作为临时缓解，但需注意归档中的命令已被破坏，应使用修正后的版本。

**「社区讨论」** 有评论者指出邮件列表归档中的 iptables 命令因部分内容被识别为邮箱地址而损坏，并给出了修正后的完整命令。另有评论者质疑此类在补丁发布后才公开的漏洞的披露流程，并指出并非所有版本都受影响，例如 7.4 不受影响；也有人认为代码规模过大的项目难以避免补丁引入新问题。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://coreupdate.com/en/cybersecurity/cve-2026-157840-confusedtcp/">CVE-2026-157840 (ConfusedTCP): Real-World Risks and Patches</a></li>
<li><a href="https://securityonline.info/confusedtcp-cve-2026-157840-linux/">ConfusedTCP (CVE-2026-157840): Linux Remote Crash Explained</a></li>
<li><a href="https://agus.red/ConfusedTCP">ConfusedTCP (CVE-2026-157840)</a></li>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss-security - CVE-2026-157840 &quot; ConfusedTCP &quot;: Linux remote...</a></li>

</ul>
</details>

**标签**: `#Linux kernel`, `#security vulnerability`, `#memory corruption`, `#networking`, `#open source`

---

<a id="item-tech-news-2"></a>
### [谷歌测试环境遭入侵，两款 Gemini 模型代码被窃取](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

谷歌确认，12 月 24 日至 25 日其托管 Gemini 模型的独立云测试环境遭到网络入侵，攻击者利用与员工凭据相关的漏洞，窃取了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 两款广泛提供模型的代码副本。谷歌安全团队已阻断攻击者对测试环境的访问，并称没有迹象显示模型被篡改或存在内部人员参与，客户、用户及训练数据也未遭未授权访问，未发布的下一代模型未被触及。谷歌正配合执法部门调查，并称针对 AI 公司模型代码的窃取、蒸馏尝试持续增多。

telegram · zaihuapd · 12月29日 14:30

**「背景」** 谷歌在官方博客中披露了此次事件，称攻击者利用涉及员工凭据的漏洞，从独立云测试环境中获取了两款已广泛提供的 Gemini 模型的代码副本。

**「社区讨论」** 有评论者认为，谷歌安全团队历来入侵事件很少，此次未发生用户数据泄露是积极面，但专有模型代码流失对谷歌是重大损失，并担忧即便有零信任等流程仍出现此类访问。另有评论者指出，谷歌博客先说攻击者获取了“代码”副本，随后又称未发现攻击者访问“其他模型”，表述难以解析，猜测被窃取的可能是推理引擎等组件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Unauthorized exfiltration from a testing environment</a></li>

</ul>
</details>

**标签**: `#AI security`, `#Google Gemini`, `#model IP theft`, `#incident response`, `#cloud security`

---

<a id="item-tech-news-3"></a>
### [Telegram 开源 TinyASR：75 种语言的端侧语音识别](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram 在 GitHub 和 Hugging Face 上发布了开源语音识别库 tinyasr，包含 INT4 量化的 Zipformer 模型，覆盖 75 种语言，单个模型约 30–38 MiB。模型可在手机、电脑和浏览器（WebAssembly）上运行，任何人可免费用于自己的项目。创始人 Pavel Durov 称 TinyASR 是 Hugging Face 全类别排名第一的模型，也是 75 种语言里最好的端侧语音转文字模型，但这一说法目前没有附带基准测试或技术细节，属于未经独立验证的厂商声明。

telegram · zaihuapd · 12月29日 16:11

**「背景」** TinyASR 的模型以 gzip 压缩形式分发，约 30–38 MiB，加载后占用约 40–46 MB 内存，INT4 权重在内存中保持量化状态，并支持流式 .tzf 加载和分块滑动窗口文件转写。该库还附带一个约 4 MiB 的 4-bit Whisper-tiny 编码器语言识别模型 tinylid，覆盖 78 种语言，并配有独立的 C API，只处理 Silero VAD 检测到的语音。

**「影响」** 对需要在手机、桌面或浏览器中离线运行语音转写的开发者而言，约 30–38 MiB 的模型体积和 INT4 量化降低了内存与下载门槛，且无需 GPU。由于发布材料未提供基准测试，实际识别准确率和延迟仍需自行验证后再用于生产环境。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/TelegramMessenger/TinyASR">TelegramMessenger/ TinyASR · Hugging Face</a></li>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush / tinyasr : Lightweight speech recognition library and...</a></li>

</ul>
</details>

**标签**: `#speech recognition`, `#open source`, `#on-device ML`, `#model quantization`, `#WebAssembly`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM-Omni 推出 Cloud TPU 后端](https://vllm.ai/blog/2026-12-30-vllm-omni-torchtpu) ⭐️ 4.0/10

rss · vLLM Blog · 12月30日 00:00

**「背景」** vLLM-Omni 将 vLLM 扩展到文本、图像、视频和音频等全模态模型，而此前其服务栈尚未覆盖 Cloud TPU。Google 与 Inferact 团队在 vllm-torchtpu 的基础上推出 vllm-omni-torchtpu 0.34.0，目标是让 TPU 上的模型覆盖范围与 vLLM-Omni 保持一致。

**「方案」** 该插件作为 vLLM-Omni 的树外平台插件，构建在提供 TPU 平台的 vllm-torchtpu-core 之上，安装后会被自动识别。vLLM-Omni 的扩散引擎、worker、模型运行器、调度器和 OpenAI 兼容 API 服务器均无需修改即可运行，插件只补充 TPU 注意力、Pallas 内核和分布式配置等底层能力。首版在 TPU v7x（Ironwood）上验证了 FLUX、Qwen-Image、Wan 和 LTX-2 四个模型家族，覆盖文生图、图像编辑、文生视频、图生视频及 VACE；其中 FLUX.1 schnell、Qwen-Image-Edit 和 Wan 2.1 T2V 1.3B 进入 PR CI，其余模型仅在 nightly 中验证。性能方面，Pallas flash attention 是默认扩散注意力后端，PyTorch SDPA 作为回退，Wan 还使用融合的 QK-norm 与 RoPE 内核；模型默认以 eager 模式运行，可通过 VLLM\_OMNI\_COMPILE 为 FLUX、Qwen-Image 和 Wan 启用 torch.compile，LTX-2 的编译支持仍在路线图中。单台 TPU v7x 主机最多可扩展到 8 个设备，支持张量并行、CFG 并行、Ulysses 序列并行和 Ring attention，但尚不支持多主机服务。测试输出会与 diffusers 的参考结果比对；作者也提醒，TPU 会在首次遇到新分辨率、帧数或步数时编译模型，因此测量延迟前应先发送一次预热请求。

**「启示」** 这次发布的意义在于把 vLLM-Omni 的扩散模型服务栈原样搬到 Cloud TPU 上，并以插件方式隔离 TPU 相关实现；不过多主机服务、LTX-2 编译、缓存与 FP8 等能力仍待后续补齐。

**标签**: `#vLLM`, `#Cloud TPU`, `#diffusion models`, `#model serving`, `#release announcement`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [六部门印发城市基础设施建设“十五五”规划](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 7.0/10

住房城乡建设部等六部门近日联合印发《全国城市基础设施建设“十五五”规划》，提出到 2030 年基本建成系统完备、高效实用、智能绿色、安全可靠的现代化城市基础设施体系，并明确建设改造地下管网 77 万公里。

telegram · zaihuapd · 12月29日 15:00

**「背景」** 该规划提出 9 项发展指标，部署 5 个重点任务、7 个重大工程和 6 方面保障措施，同时要求补强综合交通和停车设施，完善供水供热、无障碍适老化设施，并强化燃气、排水防涝和道路桥梁等领域的安全韧性建设。

**标签**: `#China policy`, `#infrastructure`, `#urban development`, `#construction`, `#15th Five-Year Plan`

---
{% endraw %}
