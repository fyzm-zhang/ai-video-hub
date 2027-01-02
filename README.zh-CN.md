# 🎬 AI Video Hub — 场景化、开箱即用的开源 AI 视频工具箱

> 告别只列链接、跑不起来的 Awesome List。按真实创作场景分类，提供 **硬件门槛 / 中文支持 / 输出形态对比矩阵**、**真实组合拳方案（Workflow Blueprints）**、**一键启动食谱 (`recipes/`)** 与 **交互式筛选网页**。

[English](./README.md) | **简体中文** | [🌐 在线筛选导航页](https://fyzm-zhang.github.io/ai-video-hub/) | [🤝 推荐项目 / 贡献指南](./CONTRIBUTING.md)

![Projects](https://img.shields.io/badge/Curated_Projects-77-blue?style=flat-square) ![Blueprints](https://img.shields.io/badge/Workflow_Blueprints-5-purple?style=flat-square) ![License](https://img.shields.io/badge/License-MIT-green?style=flat-square) ![Updated](https://img.shields.io/badge/Updated-2027-01-02-orange?style=flat-square)

---

## 🧭 快速按需求选型

| 你的需求 | 推荐首选 | 硬件门槛 |
| :--- | :--- | :--- |
| 我没有独立显卡，想输入文案一键生成短视频 | **MoneyPrinterTurbo** / **NarratoAI** | 无卡可用（API / CPU） |
| 我想给海外视频做高质量双语字幕和配音 | **VideoLingo** / **pyVideoTrans** | CPU 或 8GB 显存 |
| 我想克隆自己的声音或生成超自然中文配音 | **CosyVoice** / **Fish Speech** / **Kokoro-82M** | CPU 或 6GB~8GB 显存 |
| 我想让 Cursor / Claude Code 直接帮我剪片、出剪映草稿 | **cutcli-cookbook** / **mcp-video** | 无卡可用 |
| 我想用代码做高颜值产品宣传片 / 数据动效 | **Remotion** / **Manim** | 无卡可用 |
| 生成后的素材需要修复、布光统一、多段衔接再进剪映 | **CodeFormer** + **Light-A-Video** + **ComfyUI-Frame-Interpolation** + **pyJianYingDraft** | 8GB~16GB 显存 |
| 我有 8GB~24GB 显卡，想本地免费生成视频片段 | **Wan2.2** / **HunyuanVideo-1.5** / **LTX-Video** | 8GB~24GB+ 显存 |

## 📚 目录导航

- [🧩 真实组合拳方案 / Workflow Blueprints (5)](#workflow-blueprints)
- [🎬 文案 / 图文一键成片 (6)](#short-video-automation)
- [🎙️ 口播精剪 / 字幕 / 视频翻译 (12)](#subtitles-dubbing-clipping)
- [🤖 AI Agent / MCP / 剪映自动化 (6)](#agent-mcp-jianying)
- [💻 代码动效 & 开源剪辑器 (18)](#programmatic-and-editors)
- [🗣️ 数字人 & 嘴型同步 (6)](#digital-human-lipsync)
- [🔊 AI 配音与声音克隆 (15)](#audio-tts-voice)
- [🧠 开源底层视频生成模型 (14)](#foundation-models)
- [🚀 一键启动食谱 (`recipes/`)](#-一键启动食谱-recipes)
- [🛠️ 如何参与贡献](#️-如何参与贡献)

<a id="workflow-blueprints"></a>
## 🧩 真实组合拳方案（Workflow Blueprints）

> 单个工具往往只能解决一个环节。下面整理了 4 套经过验证的**端到端开源组合拳**，帮你直接把多个项目串成完整生产线：

### 🎙️ 零成本口播精剪 + 动效卡片流

- **适用场景**：知识科普、财经解读、小红书/抖音口播博主
- **硬件与成本**：无独立显卡可用（CPU / Apple Silicon） ｜ 完全免费（全开源本地运行）
- **工具链路**：[**FunClip**](https://github.com/modelscope/FunClip) → [**Remotion**](https://github.com/remotion-dev/remotion) → [**cutcli-cookbook**](https://github.com/xuliang2024/cutcli-cookbook)
- **落地步骤**：1) 用 FunClip 自动识别口播字幕并切掉废话气口；2) 用 Remotion 生成数据卡片、金句弹字等透明动效层；3) 用 cutcli-cookbook 组装成可二次微调的剪映草稿直接导出。

### 🌍 无显卡海外视频翻译与克隆配音流

- **适用场景**：海外科技/课程搬运、双语播客、跨境多语种分发
- **硬件与成本**：无卡可跑（CPU 或 8GB 显存加速） ｜ 开源免费 + 少量 LLM 翻译 API 费用
- **工具链路**：[**VideoLingo**](https://github.com/Huanshere/VideoLingo) → [**Fish Speech**](https://github.com/fishaudio/fish-speech) → [**pyVideoTrans**](https://github.com/jianchang512/pyvideotrans)
- **落地步骤**：1) 精品长视频用 VideoLingo 做词级对齐与 Netflix 级语义断句翻译；2) 搭配 Fish Speech 克隆原声或自定义主播音色；3) 批量高频短视频直接用 pyVideoTrans 批处理压制双语字幕。

### ⚡ 无显卡文案一键起号流

- **适用场景**：无显卡新手、图文转短视频、影视解说矩阵号
- **硬件与成本**：无独立显卡（Docker / 纯 API） ｜ 极低成本（免费素材 + 免费 TTS + 低价 LLM）
- **工具链路**：[**MoneyPrinterTurbo**](https://github.com/harry0703/MoneyPrinterTurbo) → [**NarratoAI**](https://github.com/linyqh/NarratoAI) → [**Kokoro-82M**](https://github.com/hexgrad/kokoro)
- **落地步骤**：1) 通用图文/语录赛道用 MoneyPrinterTurbo 输入主题一键成片；2) 影视解说赛道用 NarratoAI 自动看片写稿剪辑；3) 若想在无卡环境下离线生成高质英文配音，可无缝接入轻量模型 Kokoro-82M。

### 🎞️ 消费级显卡本地 AI 漫剧 / 故事片流

- **适用场景**：AI 短剧/漫剧创作者、有 12GB~24GB 显卡的本地党
- **硬件与成本**：推荐 12GB~24GB+ 显存 ｜ 本地完全免费（零云端算力费）
- **工具链路**：[**ComfyUI-VideoHelperSuite**](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) → [**Wan2.1**](https://github.com/Wan-Video/Wan2.1) → [**CosyVoice**](https://github.com/QwenAudio/CosyVoice) → [**LivePortrait**](https://github.com/KwaiVGI/LivePortrait)
- **落地步骤**：1) 在 ComfyUI 中搭配 VideoHelperSuite 与 Wan2.1 / LTX-Video 批量生成分镜视频；2) 用 CosyVoice 为不同角色生成带情绪控制的中文台词；3) 用 LivePortrait / MuseTalk 对齐角色嘴型与微表情，最后合轨出片。

### ✨ 生成后精修流：素材修复 → 布光统一 → 多段衔接 → 进剪映

- **适用场景**：解决 AI 视频“生成后串不起来”痛点的中高级创作者与后期流程
- **硬件与成本**：推荐 8GB~16GB+ 显存（ComfyUI + 剪映协同） ｜ 完全免费（全开源本地运行）
- **工具链路**：[**CodeFormer**](https://github.com/sczhou/CodeFormer) → [**Light-A-Video**](https://github.com/bcmi/Light-A-Video) → [**ComfyUI-Frame-Interpolation**](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) → [**Video2X**](https://github.com/k4yt3x/video2x) → [**pyJianYingDraft**](https://github.com/GuanYixuan/pyJianYingDraft)
- **落地步骤**：1) 先用 CodeFormer 修复生成画面中崩坏的人脸与细节；2) 用 Light-A-Video 或 IC-Light 统一多段镜头的色温与布光方向；3) 在 ComfyUI 中用 Frame-Interpolation（RIFE/FILM）与 VideoHelperSuite 做多段无缝补帧衔接，并用 Video2X 超分拉满画质；4) 最后通过 pyJianYingDraft / VectCutAPI 批量导入剪映草稿完成调色、转场与终剪。

<a id="short-video-automation"></a>
## 🎬 文案 / 图文一键成片

_输入主题、脚本或素材，全自动生成配音、字幕与成片，适合短视频起号与解说类内容。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**MoneyPrinterTurbo**](https://github.com/harry0703/MoneyPrinterTurbo) ⭐151.1k | 输入一个关键词或主题，自动生成文案、匹配高清素材、配音与字幕，一键输出横/竖屏短视频。 | 无卡可用（纯 API / CPU） | MP4 成片 | 仅成片/素材 | [🚀 食谱](./recipes/money-printer-turbo/README.md) |
| [**ShortGPT**](https://github.com/RayVentura/ShortGPT) ⭐8.3k | 面向 TikTok / YouTube Shorts / Reels 的自动化视频生成框架，支持多语言配音与素材检索。 | 无卡可用（纯 API / CPU） | MP4 成片 | 仅成片/素材 | — |
| [**OpenReels**](https://github.com/tsensei/OpenReels) ⭐281 | 一条 Docker 或 CLI 命令将主题自动转化为可发布短视频，实时流式展示调研、脚本、配音与渲染进度。 | 无卡可用（纯 API / Docker） | MP4 成片 | 仅成片/素材 | — |
| [**NarratoAI**](https://github.com/linyqh/NarratoAI) ⭐12.3k | 专注“影视解说”的一站式自动化工具，利用多模态大模型理解画面、撰写解说词、自动剪辑与配音。 | 无卡可用（调用多模态 API） | MP4 成片 | 仅成片/素材 | — |
| [**StoryFlicks**](https://github.com/alecm20/story-flicks) ⭐2.6k | 一键 AI 故事短视频生成器，集成 DeepSeek/OpenAI/Ollama 文案、分镜生图、多语种 TTS 配音与字幕，支持 Docker 快速部署。 | 无卡可用（纯 API / Docker） | MP4 故事成片 | 仅成片/素材 | — |
| [**StoryDiffusion**](https://github.com/HVision-NKU/StoryDiffusion) ⭐6.5k | 南开大学开源的一贯性故事分镜与长序列视频生成框架，通过一致自注意力机制保持多镜头主角形象稳定，非常适合 AI 漫剧与绘本故事创作。 | 推荐 12GB~16GB+ 显存 | 连贯分镜图 / 故事 MP4 | 🧩 ComfyUI | — |

<a id="subtitles-dubbing-clipping"></a>
## 🎙️ 口播精剪 / 字幕 / 视频翻译

_面向口播、播客、长视频的自动字幕对齐、多语种配音翻译、去气口与智能切片工具。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**VideoLingo**](https://github.com/Huanshere/VideoLingo) ⭐19.9k | 追求 Netflix 级字幕体验的全自动视频翻译与配音工具：支持词级对齐、语义断句、多步反思翻译与音色克隆。 | CPU 可跑 / 推荐 8GB+ 显存 | 双语字幕 / 配音成片 | 🎞️ NLE/字幕轨 | [🚀 食谱](./recipes/videolingo-quick-start/README.md) |
| [**pyVideoTrans**](https://github.com/jianchang512/pyvideotrans) ⭐20.2k | 对桌面端小白极度友好的开源视频翻译配音软件，支持批量识别、翻译、配音与硬字幕合成。 | 无卡可用（支持 CPU / GPU 加速） | 配音成片 / SRT 字幕 | 🎞️ NLE/字幕轨 | — |
| [**FunClip**](https://github.com/modelscope/FunClip) ⭐6.7k | 阿里通义开源的自动化视频剪辑工具，集成 FunASR 中文高精度识别，支持按文字、说话人或 LLM 智能切片。 | CPU 可跑 / 8GB 显存更流畅 | 切片成片 / SRT 字幕 | 🎞️ NLE/字幕轨 | — |
| [**ai-video-editor**](https://github.com/ChinmayBhattt/ai-video-editor) | 基于 faster-whisper 与 FFmpeg 的本地口播剪辑技能工具，自动去除静音气口、口误片段并同步字幕。 | 无卡可用（CPU / Apple Silicon 均可） | 精剪 MP4 | 仅成片/素材 | — |
| [**VideoCaptioner（卡卡字幕助手）**](https://github.com/WEIFENG2333/VideoCaptioner) ⭐16.9k | 基于大语言模型的开源智能字幕助手，全自动完成语音识别、语义断句、错别字校正、多语种翻译与高颜值字幕压制。 | 无卡可用（支持 CPU / 在线接口 / GPU） | ASS / SRT 字幕 / 压制 MP4 | 🎞️ NLE/字幕轨 | [🚀 食谱](./recipes/video-captioner/README.md) |
| [**OpenCreator (原 KrillinAI)**](https://github.com/krillinai/OpenCreator) ⭐15.2k | 全自动视频翻译、配音与多平台本地化创作工作台，支持 120+ 语种、声音克隆、智能排版与横竖屏自适应输出。 | 无卡可用（CPU / Docker / API） | 多语种配音成片 / 字幕 | 仅成片/素材 | — |
| [**Auto-Editor**](https://github.com/WyattBlue/auto-editor) ⭐6.7k | 极速命令行口播粗剪神器，按音频音量/画面动作自动切除静音气口与无效片段，并支持直接导出 Premiere、DaVinci、Final Cut 时间线。 | 无卡可用（纯 CPU 极速运行） | 精剪 MP4 / PR·达芬奇·FCPX 时间线 | 🎞️ NLE/字幕轨 | — |
| [**WhisperX**](https://github.com/m-bain/whisperX) ⭐27.2k | 基于 Faster-Whisper 的工业级语音识别与强制对齐引擎，支持精准到毫秒的逐字时间戳与多人说话人分离，是口播动效卡点与多人口播字幕的底层基石。 | CPU 可跑 / 推荐 4GB~8GB 显存极速推理 | 词级 JSON / SRT / VTT 字幕 | 🎞️ NLE/字幕轨 | — |
| [**yt-dlp**](https://github.com/yt-dlp/yt-dlp) ⭐219.0k | 开源全网音视频与字幕下载神器，支持 YouTube、B站等上千个平台，是海外视频二创、B-roll 采集与 AI 字幕翻译流水线的标准入口。 | 无卡可用（纯 CPU 命令行） | MP4 / 音频 / 原始字幕 | 仅成片/素材 | — |
| [**BiliNote**](https://github.com/JefferyHcool/BiliNote) ⭐8.0k | 开源 AI 视频拉片与图文笔记助手，输入 B站 / YouTube / 本地视频自动转写、提炼结构化大纲并截取关键时间点画面，极其适合二创拆解与选题研究。 | 无卡可用（CPU / API / Docker） | 带时间戳截图的 Markdown 笔记 | 仅成片/素材 | — |
| [**WhisperLiveKit**](https://github.com/QuentinFuxa/WhisperLiveKit) ⭐11.5k | 开源本地实时流式语音识别与字幕工具箱，支持超低延迟边录边出字幕、多人说话人分离与实时翻译，适合直播、录屏与播客实时字幕。 | CPU 可跑 / 推荐 4GB+ 显存或 Apple Silicon | 实时字幕流 / SRT 字幕 | 🎞️ NLE/字幕轨 | — |
| [**Faster-Whisper**](https://github.com/SYSTRAN/faster-whisper) ⭐28.0k | 基于 CTranslate2 重写的高速 Whisper 语音识别引擎，推理速度比原版快 4 倍且显存占用减半，是绝大多数开源字幕与口播剪辑流水线的首选底层 ASR。 | 无卡可用（CPU / INT8 量化极速推理） | 高精度字幕时间戳 / 转写文本 | 🎞️ NLE/字幕轨 | — |

<a id="agent-mcp-jianying"></a>
## 🤖 AI Agent / MCP / 剪映自动化

_让 Claude Code、Cursor 等 AI Agent 直接剪辑视频、操作时间线或生成可编辑的剪映草稿。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**OpenMontage**](https://github.com/OpenMontageInc/OpenMontage) ⭐91.5k | 开源 Agent 驱动的视频制作系统，内置数十条生产管线与海量 Agent Skills，可直接接入 Claude Code、Cursor 等。 | 无卡可用（Agent 编排 + API） | 成片 / 编排工程 | 仅成片/素材 | — |
| [**mcp-video**](https://github.com/inematds/mcp-video) ⭐5 | 面向 AI Agent 的视频剪辑 MCP Server 与 CLI，封装近百个 FFmpeg、字幕、音频与画质检测工具。 | 无卡可用（本地 FFmpeg） | MP4 成片 / 处理后素材 | 仅成片/素材 | — |
| [**cutcli-cookbook**](https://github.com/xuliang2024/cutcli-cookbook) ⭐189 | 专为剪映 / CapCut 打造的 CLI 食谱与 JSON 模板库，让 Cursor、Claude Code 或 MCP 直接生成可二次编辑的剪映草稿。 | 无卡可用（需本机安装剪映/CapCut） | 剪映 / CapCut 可编辑草稿 | ✂️ 剪映草稿 / 🎞️ NLE/字幕轨 | — |
| [**InsightCut**](https://github.com/SkyNotSilent/insightcut-jianying-image-video) ⭐114 | 本地优先的 AI 视频工作台，打通脚本转分镜、配音、图生视频、字幕排版并直接导出剪映草稿。 | 无卡可用（云端模型 API） | 剪映草稿 / 成片 | ✂️ 剪映草稿 / 🎞️ NLE/字幕轨 | — |
| [**pyJianYingDraft**](https://github.com/GuanYixuan/pyJianYingDraft) ⭐5.4k | 轻量灵活的 Python 剪映草稿生成库，支持用代码批量添加音视频轨道、字幕、关键帧、特效与转场，直接导出剪映可编辑草稿。 | 无卡可用（需本机安装剪映） | 剪映可编辑草稿 | ✂️ 剪映草稿 / 🎞️ NLE/字幕轨 | — |
| [**VectCutAPI**](https://github.com/sun-guannan/VectCutAPI) ⭐2.4k | 面向剪映 / CapCut 的开源自动化剪辑 API 与 MCP 服务，支持程序化生成多轨时间线、特效、字幕与草稿，让 AI Agent 直接驱动视频剪辑流水线。 | 无卡可用（需本机安装剪映/CapCut） | 剪映 / CapCut 可编辑草稿 | ✂️ 剪映草稿 / 🎞️ NLE/字幕轨 | — |

<a id="programmatic-and-editors"></a>
## 💻 代码动效 & 开源剪辑器

_用前端代码生成高精度动效视频，或开源替代剪映/CapCut、ComfyUI 视频节点工作流。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Remotion**](https://github.com/remotion-dev/remotion) ⭐82.0k | 用 React / HTML / CSS 写代码生成帧级精准动效视频的行业标准框架，极其适合搭配 AI 写产品宣传片与数据可视化视频。 | 无卡可用（Node.js + Chrome 渲染） | MP4 / WebM / GIF | 🎞️ NLE/字幕轨 | [🚀 食谱](./recipes/remotion-starter/README.md) |
| [**OpenCut**](https://github.com/OpenCut-app/OpenCut) ⭐101.2k | 开源免费、注重隐私的 CapCut / 剪映替代剪辑器，支持 Web 端与桌面端多轨时间线剪辑，无水印、无订阅限制。 | 无卡可用（现代浏览器即可） | MP4 成片 / 工程文件 | 🎞️ NLE/字幕轨 | — |
| [**ComfyUI-VideoHelperSuite**](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) ⭐2.0k | ComfyUI 视频工作流的必备节点套件，支持视频抽帧、合并、音画同步与批量编码，是本地节点流编排的基石。 | 需配合 ComfyUI（推荐 12GB+ 显存） | MP4 / GIF / 帧序列 | 🧩 ComfyUI | — |
| [**ComfyUI-WanVideoWrapper**](https://github.com/kijai/ComfyUI-WanVideoWrapper) ⭐6.9k | ComfyUI 社区运行 Wan2.1/2.2 与 SkyReels-V2 等视频大模型的事实标准节点封装，集成量化、TeaCache 加速与显存优化。 | 需配合 ComfyUI（推荐 12GB+ 显存） | MP4 视频片段 / ComfyUI 工作流 | 🧩 ComfyUI | — |
| [**LosslessCut**](https://github.com/mifi/lossless-cut) ⭐47.7k | 基于 FFmpeg 的跨平台开源无损剪辑“瑞士军刀”，无需重新编码即可秒级裁切、合并、抽轨与批量导出长视频素材。 | 无卡可用（Win / macOS / Linux 桌面端） | 无损裁切 MP4 / 音视频轨道 | 🎞️ NLE/字幕轨 | — |
| [**Video2X**](https://github.com/k4yt3x/video2x) ⭐23.3k | 开源机器学习视频超分放大与补帧框架，一键将 480p/720p 的低清或低帧率 AI 视频提升至 1080p/4K 并丝滑补帧。 | 推荐 4GB~8GB+ 显存（支持 Vulkan / CUDA / Docker） | 超分 / 补帧高清 MP4 | 仅成片/素材 | — |
| [**Manim (Community)**](https://github.com/ManimCommunity/manim) ⭐45.1k | 源自 3Blue1Brown 的开源 Python 代码动画引擎，极其适合搭配 AI 编程助手自动生成数学、算法、财经与科技科普解说动画。 | 无卡可用（纯 CPU / Python 渲染） | 高精度 MP4 / GIF 动画 | 仅成片/素材 | — |
| [**MoviePy**](https://github.com/Zulko/moviepy) ⭐15.4k | 经典的 Python 编程式视频剪辑与合成库，支持脚本化剪切、拼接、字幕叠加、画中画与音频混音，被广泛用作 AI 视频自动化流水线的渲染引擎。 | 无卡可用（Python + FFmpeg） | MP4 / GIF 成片 | 🎞️ NLE/字幕轨 | — |
| [**ComfyUI-LTXVideo**](https://github.com/Lightricks/ComfyUI-LTXVideo) ⭐4.4k | Lightricks 官方维护的 ComfyUI 节点扩展，开箱即用支持 LTX-Video 极速文/图生视频、首尾帧控制与实时分镜迭代工作流。 | 需配合 ComfyUI（推荐 12GB+ 显存） | MP4 视频片段 / ComfyUI 工作流 | 🧩 ComfyUI | — |
| [**IC-Light**](https://github.com/lllyasviel/IC-Light) ⭐8.6k | 张吕敏（lllyasviel）开源的精准重打光与布光统一神器，支持按文本或参考背景统一前景人物与场景光照，广泛集成于 ComfyUI 后期工作流。 | 推荐 8GB+ 显存 | 重打光帧序列 / 图像 | 🧩 ComfyUI | — |
| [**Light-A-Video**](https://github.com/bcmi/Light-A-Video) ⭐538 | 免训练的零样本视频重打光框架，通过渐进式光照融合实现跨帧一致的视频布光统一，有效解决多段 AI 素材光影跳变与闪烁问题。 | 推荐 12GB~16GB+ 显存 | 布光统一 MP4 视频 | 🧩 ComfyUI | — |
| [**CodeFormer**](https://github.com/sczhou/CodeFormer) ⭐18.3k | 经典高星开源人脸与视频素材画质修复模型，专为修复 AI 生成视频中的人脸畸变、模糊与压缩伪影打造，ComfyUI 与后期管线标配。 | 推荐 6GB~8GB+ 显存（支持 CPU） | 修复后高清 MP4 / 帧序列 | 🧩 ComfyUI | — |
| [**ComfyUI-Frame-Interpolation**](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) ⭐1.1k | ComfyUI 社区标配的视频补帧与多段衔接节点套件，集成 RIFE、FILM 等主流插帧模型，轻松消除多段 AI 视频拼接时的卡顿与跳帧。 | 需配合 ComfyUI（推荐 8GB+ 显存） | 丝滑补帧 MP4 / ComfyUI 节点流 | 🧩 ComfyUI | — |
| [**RobustVideoMatting**](https://github.com/PeterL1n/RobustVideoMatting) ⭐9.8k | 经典开源实时逐帧视频人像抠像引擎（无需绿幕），支持输出带透明通道前景层，常用于口播人像置于背景大字/图表前方的精剪包装。 | 4GB+ 显存即可实时 / 支持 ONNX 与 CoreML | 透明通道人像前景 / Alpha 遮罩 | 🧩 ComfyUI / 🎞️ NLE/字幕轨 | — |
| [**HyperFrames**](https://github.com/heygen-com/hyperframes) ⭐115.3k | HeyGen 开源的程序化 HTML/GSAP 视频创作与可视化工作室框架，支持代码驱动多轨时间轴、关键帧动效、调色与 AI Agent 协作渲染（可搭配社区简体中文汉化包 hyperframes-zh 使用）。 | 无卡可用（Node.js + 浏览器渲染） | MP4 成片 / 可编辑 Studio 工程 | 🎞️ NLE/字幕轨 | — |
| [**Real-ESRGAN**](https://github.com/xinntao/Real-ESRGAN) ⭐38.6k | 开源图像与视频超分修复的行业标杆模型，专门针对实拍与动漫风格 AI 生成视频做清晰度放大与压缩伪影去除，广泛内置于 ComfyUI 与各大后期工具。 | 4GB+ 显存即可（支持 NCNN/Vulkan 跨平台） | 高清超分 MP4 / 帧序列 | 🧩 ComfyUI / 🎞️ NLE/字幕轨 | — |
| [**Practical-RIFE**](https://github.com/hzwer/Practical-RIFE) ⭐1.1k | RIFE 实时视频插帧/补帧算法的官方工程化实现，可将 16fps/24fps 的 AI 生成视频极速补帧至 60fps 并平滑多段衔接过渡。 | 4GB~8GB+ 显存即可极速运行 | 高帧率丝滑 MP4 | 🧩 ComfyUI / 🎞️ NLE/字幕轨 | — |
| [**ComfyUI**](https://github.com/Comfy-Org/ComfyUI) ⭐154.4k | 开源节点式 AI 图像与视频工作流编排总枢纽，原生及插件生态全面覆盖 Wan2.2、HunyuanVideo、LTX-Video、IC-Light、CodeFormer 等全链路视频生成与后期节点。 | 推荐 8GB~24GB+ 显存（支持 Apple Silicon / CPU） | MP4 / 帧序列 / 可复用 JSON 节点工作流 | 🧩 ComfyUI / 🎞️ NLE/字幕轨 | — |

<a id="digital-human-lipsync"></a>
## 🗣️ 数字人 & 嘴型同步

_让静态人像开口说话或精准对齐口播音频嘴型，适合虚拟主播与多语种口播。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**LivePortrait**](https://github.com/KwaiVGI/LivePortrait) ⭐19.9k | 快手开源的高效人像动画框架，支持用驱动视频精准控制静态照片的表情、眼神与头部动作，推理速度快且可控性强。 | 推荐 8GB+ 显存（支持 Apple Silicon） | MP4 成片 | 🧩 ComfyUI | — |
| [**MuseTalk**](https://github.com/TMElyralab/MuseTalk) ⭐7.4k | 腾讯音乐开源的实时高质量嘴型同步框架，支持中英日等多语种音频驱动数字人说话，适合实时播报与多语种口播。 | 推荐 8GB~12GB+ 显存 | MP4 成片 | 🧩 ComfyUI | — |
| [**EchoMimicV2**](https://github.com/antgroup/echomimic_v2) ⭐4.7k | 蚂蚁集团开源的音频驱动半身数字人框架，可根据口播音频同步生成自然的表情、嘴型与手势动作。 | 推荐 12GB+ 显存 | MP4 半身数字人视频 | 🧩 ComfyUI | — |
| [**LatentSync**](https://github.com/bytedance/LatentSync) ⭐6.5k | 字节跳动开源的高清音频驱动对口型框架，基于潜在扩散模型端到端生成精准唇形与面部细节，支持 512x512 高清嘴部渲染。 | 推荐 8GB~12GB+ 显存 | 对口型 MP4 成片 | 🧩 ComfyUI | — |
| [**HunyuanVideo-Avatar**](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar) ⭐2.2k | 腾讯混元开源的音频驱动高保真数字人生成框架，支持多角色对话视频、音频情绪控制与高度一致的人物形象保持。 | 推荐 16GB~24GB+ 显存（支持 TeaCache 加速） | 高保真数字人 MP4 | 仅成片/素材 | — |
| [**InfiniteTalk**](https://github.com/MeiGen-AI/InfiniteTalk) ⭐8.6k | 美团 MeiGen 开源的无限时长音频驱动数字人框架，长视频中依然保持精准嘴型、表情与身体动作一致，适合长口播与播客虚拟主播。 | 推荐 16GB~24GB+ 显存（支持量化 / ComfyUI） | 长时数字人口播 MP4 | 🧩 ComfyUI | — |

<a id="audio-tts-voice"></a>
## 🔊 AI 配音与声音克隆

_视频的半条命是声音。精选开源高自然度语音合成（TTS）与少样本/零样本声音克隆工具。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Fish Speech**](https://github.com/fishaudio/fish-speech) ⭐34.4k | 目前口碑顶级的开源多语种 TTS 与零样本声音克隆框架，中英日等语种自然度极高，适合高质量口播与解说配音。 | 推荐 8GB+ 显存（支持 Apple Silicon / CPU） | WAV / MP3 配音 | 仅成片/素材 | — |
| [**CosyVoice**](https://github.com/QwenAudio/CosyVoice) ⭐25.0k | 阿里通义实验室开源的多语种语音生成大模型，支持零样本声音克隆、跨语种合成以及自然语言指令控制情绪与方言。 | 推荐 8GB+ 显存 | WAV 配音音频 | 仅成片/素材 | — |
| [**F5-TTS**](https://github.com/SWivid/F5-TTS) ⭐15.8k | 基于流匹配与 DiT 架构的非自回归语音合成模型，零样本声音克隆速度快、吞字少，非常适合中英文解说配音。 | 推荐 6GB~8GB+ 显存（CPU 可跑） | WAV 配音音频 | 仅成片/素材 | — |
| [**GPT-SoVITS**](https://github.com/RVC-Boss/GPT-SoVITS) ⭐364 | 开源社区生态最成熟的少样本声音克隆与语音转换 WebUI，仅需 5 秒参考或 1 分钟微调即可克隆逼真个人/角色音色。 | 推荐 6GB~8GB+ 显存（推理支持 CPU） | WAV 配音音频 / 定制音色模型 | 仅成片/素材 | — |
| [**Kokoro-82M**](https://github.com/hexgrad/kokoro) ⭐11.1k | 仅 8200 万参数的超轻量开源 TTS 模型，无独立显卡仅靠普通 CPU 也能极速离线生成接近商业级的自然语音。 | 无卡可用（CPU 极速推理） | WAV 配音音频 | 仅成片/素材 | — |
| [**Chatterbox**](https://github.com/resemble-ai/chatterbox) ⭐29.3k | Resemble AI 开源的 MIT 协议工业级多语种 TTS 与零样本声音克隆模型，首创情绪强度/表现力控制，非常适合视频旁白与角色配音。 | 推荐 6GB~8GB+ 显存（支持 Apple Silicon / CPU） | WAV 配音音频 | 仅成片/素材 | — |
| [**Dia TTS**](https://github.com/nari-labs/dia) ⭐19.4k | Nari Labs 开源的 1.6B 对话级语音合成模型，一次推理即可生成超逼真的双人播客/情景对话音频，原生支持笑声、叹气等非语言情绪标签。 | 推荐 8GB~10GB+ 显存 | 双人对话 WAV 音频 | 仅成片/素材 | — |
| [**Orpheus-TTS**](https://github.com/canopyai/Orpheus-TTS) ⭐6.4k | 基于 Llama-3B 底座的开源情感语音合成与零样本声音克隆框架，支持低延迟流式输出与 `<laugh>`、`<sigh>` 等丰富情绪标签。 | 推荐 8GB~12GB+ 显存 | 情感配音 WAV 音频 | 仅成片/素材 | — |
| [**ACE-Step 1.5**](https://github.com/ACE-Music/ACE-Step-1.5) ⭐16.8k | ACE Studio 与阶跃星辰联合开源的音乐生成基础大模型，支持本地免费生成高质量无版权背景音乐（BGM）与人声歌曲，彻底规避短视频配乐版权风险。 | 推荐 8GB~12GB+ 显存 | 无版权 BGM / 歌曲 WAV | 仅成片/素材 | — |
| [**MMAudio**](https://github.com/hkchengrex/MMAudio) ⭐2.5k | CVPR 2025 开源视频转音频模型：读取画面内容自动生成精准同步的音效与环境音，为无声 AI 视频一键补上拟音。 | 推荐 6GB~8GB+ 显存 | 同步音效 WAV / 配音效 MP4 | 🧩 ComfyUI | — |
| [**IndexTTS**](https://github.com/index-tts/index-tts) ⭐25.7k | B站开源的工业级高可控零样本 TTS 与声音克隆系统，支持音色与情绪解耦控制、精准语速/时长对齐，中文口播与多语种配音表现极佳。 | 推荐 8GB+ 显存 | 高自然度 WAV 配音 | 仅成片/素材 | — |
| [**VoxCPM**](https://github.com/OpenBMB/VoxCPM) ⭐45.0k | 面壁智能开源的免分词器多语种 TTS 与声音克隆模型（基于 MiniCPM 底座），支持 48kHz 录音棚级音质与自然语言音色设计（Voice Design）。 | 推荐 8GB+ 显存 | 48kHz 高清配音 WAV | 仅成片/素材 | — |
| [**HunyuanVideo-Foley**](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) ⭐1.1k | 腾讯混元开源的端到端文本/视频转音频（TV2A）拟音生成框架，根据画面动作与语义自动生成高保真、精准卡点的同步音效与环境声。 | 推荐 12GB~16GB+ 显存 | 同步拟音 WAV / 配音效 MP4 | 🧩 ComfyUI | — |
| [**Demucs**](https://github.com/facebookresearch/demucs) ⭐10.5k | Meta 开源的高精度音源与人声/背景乐分离工具，在视频翻译配音与二创中用于干净剥离原片人声、完整保留原 BGM 与环境音效。 | CPU 可跑 / 4GB+ 显存极速推理 | 分离人声轨 / 纯伴奏与音效 WAV | 🎞️ NLE/字幕轨 | — |
| [**Ultimate Vocal Remover (UVR)**](https://github.com/Anjok07/ultimatevocalremovergui) ⭐28.5k | 全网口碑第一的图形化 AI 人声/伴奏/去混响分离神器（内置 Mel-Band Roformer、BS-Roformer、SCNet 等顶级模型与 CLI），口播降噪与视频二创剥离原声必备。 | CPU 可跑 / 推荐 4GB~8GB+ 显存加速 | 纯净人声 / 无损伴奏 WAV | 🎞️ NLE/字幕轨 | — |

<a id="foundation-models"></a>
## 🧠 开源底层视频生成模型

_可本地部署或微调的文生视频 / 图生视频基础大模型，适合有 GPU 算力的开发者。_

| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Wan2.1**](https://github.com/Wan-Video/Wan2.1) ⭐17.8k | 阿里云通义万相开源视频大模型套件，涵盖 1.3B（消费级显卡可跑）到 14B 旗舰版，原生支持中英文画面文字生成。 | 1.3B 需 8GB+ / 14B 需 24GB+ 显存 | MP4 视频片段 | 🧩 ComfyUI | — |
| [**HunyuanVideo**](https://github.com/Tencent-Hunyuan/HunyuanVideo) ⭐13.0k | 腾讯开源的大规模文生视频基础模型，画面质感与运动一致性表现突出，社区生态及 ComfyUI 支持非常完善。 | 推荐 24GB+ 显存（量化版可降至 12GB~16GB） | MP4 视频片段 | 🧩 ComfyUI | — |
| [**LTX-Video**](https://github.com/Lightricks/LTX-Video) ⭐11.9k | Lightricks 开源的高速 DiT 视频生成模型，主打极速推理与低延迟实时预览，适合交互式迭代分镜。 | 12GB+ 显存即可流畅运行 | MP4 视频片段 | 🧩 ComfyUI | — |
| [**CogVideoX**](https://github.com/zai-org/CogVideo) ⭐13.4k | 智谱清言团队开源的文生视频与图生视频大模型，提供完整微调与推理代码，适合消费级/专业级显卡本地部署。 | 12GB~24GB+ 显存 | MP4 视频片段 | 🧩 ComfyUI | — |
| [**Open-Sora**](https://github.com/hpcaitech/Open-Sora) ⭐30.0k | HPC-AI Tech 开源的全流程视频生成模型与训练框架，包含数据预处理、训练脚本与预训练权重，适合研究与定制训练。 | 推荐 24GB+ 显存 | MP4 视频片段 | 仅成片/素材 | — |
| [**FramePack**](https://github.com/lllyasviel/FramePack) ⭐17.6k | ControlNet/Fooocus 作者开源的低显存视频生成框架，通过上下文压缩与逐帧预测技术，仅需 6GB 显存即可本地运行 13B 级视频大模型。 | 最低 6GB 显存（消费级笔记本可跑） | MP4 长视频片段 | 🧩 ComfyUI | — |
| [**SkyReels-V2**](https://github.com/SkyworkAI/SkyReels-V2) ⭐7.9k | 昆仑万维开源的无限时长电影级视频生成模型，采用 Diffusion Forcing 架构，支持故事板分镜、运镜控制与主体一致性生成。 | 推荐 16GB~24GB+ 显存（支持量化/多卡） | MP4 长视频片段 | 🧩 ComfyUI | — |
| [**Wan2.2**](https://github.com/Wan-Video/Wan2.2) ⭐21.2k | 阿里云通义万相新一代 MoE 架构旗舰开源视频大模型，涵盖 5B 高效版与 27B MoE 旗舰版，支持电影级文/图生视频、音频驱动与角色动画。 | 5B 需 12GB~24GB / 旗舰版需 24GB+ 显存 | 720p MP4 视频片段 | 🧩 ComfyUI | — |
| [**Step-Video-T2V**](https://github.com/stepfun-ai/Step-Video-T2V) ⭐3.2k | 阶跃星辰开源的 300 亿参数中英双语文生视频大模型（MIT 协议），支持最高 204 帧长镜头生成，运动连贯与语义理解表现出色。 | 多卡 / 高显存 GPU（适合算力集群与研究微调） | MP4 长镜头视频 | 仅成片/素材 | — |
| [**VACE**](https://github.com/ali-vilab/VACE) ⭐4.1k | 阿里通义开源的一体化视频生成与编辑大模型（基于 Wan2.1/LTX），支持参考图生视频、局部遮罩重绘、视频风格迁移与动作控制。 | 推荐 16GB~24GB+ 显存（支持 ComfyUI 节点） | 编辑/生成 MP4 视频 | 🧩 ComfyUI | — |
| [**HunyuanVideo-1.5**](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) ⭐4.7k | 腾讯混元开源的轻量高效 8.3B 文/图生视频大模型，采用 SSTA 注意力与步数蒸馏优化，在消费级单卡（如 RTX 4090）上即可高效推理与 LoRA 微调。 | 推荐 16GB~24GB 显存（消费级单卡友好） | 高清 MP4 视频片段 | 🧩 ComfyUI | — |
| [**LongCat-Video**](https://github.com/meituan-longcat/LongCat-Video) ⭐10.0k | 美团开源的统一基础视频生成大模型框架，支持文生视频、图生视频、长视频续写与交互式视频生成，衍生生态覆盖数字人对话场景。 | 推荐 16GB~24GB+ 显存 | 长视频 / 交互 MP4 片段 | 🧩 ComfyUI | — |
| [**SkyReels-A2**](https://github.com/SkyworkAI/SkyReels-A2) ⭐715 | 昆仑万维开源的多主体元素合成视频框架（Elements-to-Video），支持将多个指定人物、道具与背景组合进同一镜头并保持外观高度一致。 | 推荐 16GB~24GB+ 显存 | 多主体合成 MP4 片段 | 🧩 ComfyUI | — |
| [**LTX-2**](https://github.com/Lightricks/LTX-2) ⭐10.9k | Lightricks 新一代开源 DiT 音画同步视频大模型，单次推理即可原生生成带同步音频与音效的多镜头高清视频，支持本地量化部署与 ComfyUI 集成。 | 推荐 16GB~24GB+ 显存（支持量化部署） | 原生音画同步 MP4 视频 | 🧩 ComfyUI | — |

---

## 🚀 一键启动食谱 (`recipes/`)

针对高频项目，我们整理了经过验证的 Docker / 本地一键运行指南与常见避坑清单：

- [MoneyPrinterTurbo 一键启动与避坑](./recipes/money-printer-turbo/README.md)
- [Remotion 代码视频极速上手](./recipes/remotion-starter/README.md)
- [VideoLingo 视频翻译配音快速部署](./recipes/videolingo-quick-start/README.md)
- [VideoCaptioner（卡卡字幕助手）一键上手与避坑](./recipes/video-captioner/README.md)

## 🛠️ 如何参与贡献

本仓库由 `data/projects.json` 单一数据源驱动：

1. Fork 本仓库并在 `data/projects.json` 中添加你推荐的开源 AI 视频项目或组合拳方案。
2. 运行 `python3 scripts/build_readme.py` 自动同步中英文 README 与前端导航页数据。
3. 提交 Pull Request！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

---

如果这个项目帮你省下了踩坑时间，欢迎点一个 ⭐ **Star** 支持持续更新！
