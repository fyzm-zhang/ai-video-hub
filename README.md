# 🎬 AI Video Hub — Ready-to-Run Open-Source AI Video Toolkit

> More than just another link dump. Curated by **real creation workflows** with a **hardware / cost / output comparison matrix**, **end-to-end workflow blueprints**, **ready-to-run recipes (`recipes/`)**, and an **interactive filterable web catalog**.

**English** | [简体中文](./README.zh-CN.md) | [🌐 Interactive Web Catalog](https://fyzm-zhang.github.io/ai-video-hub/) | [🤝 Contributing](./CONTRIBUTING.md)

![Projects](https://img.shields.io/badge/Curated_Projects-77-blue?style=flat-square) ![Blueprints](https://img.shields.io/badge/Workflow_Blueprints-5-purple?style=flat-square) ![License](https://img.shields.io/badge/License-MIT-green?style=flat-square) ![Updated](https://img.shields.io/badge/Updated-2027-01-02-orange?style=flat-square)

---

## 🧭 Quick Picker

| What do you want to build? | Top Picks | Hardware |
| :--- | :--- | :--- |
| One-click short videos from a topic (no GPU) | **MoneyPrinterTurbo** / **ShortGPT** / **OpenReels** | No GPU (API / CPU) |
| High-quality video translation, subtitles & dubbing | **VideoLingo** / **pyVideoTrans** | CPU or 8GB VRAM |
| Open-source voiceover & voice cloning (TTS) | **Fish Speech** / **CosyVoice** / **Kokoro-82M** | CPU or 6–8GB VRAM |
| Let Claude Code / Cursor edit videos or CapCut drafts | **OpenMontage** / **mcp-video** / **cutcli-cookbook** | No GPU |
| Code-driven product launch & motion graphics videos | **Remotion** / **Manim** | No GPU |
| Post-gen polish: restore, relight, stitch & edit in CapCut | **CodeFormer** + **Light-A-Video** + **ComfyUI-Frame-Interpolation** + **pyJianYingDraft** | 8–16GB VRAM |
| Self-hosted local video generation on your own GPU | **Wan2.2** / **HunyuanVideo-1.5** / **LTX-Video** | 8GB–24GB+ VRAM |

## 📚 Categories

- [🧩 Workflow Blueprints (5)](#workflow-blueprints)
- [🎬 Script-to-Video Automation (6)](#short-video-automation)
- [🎙️ Subtitles, Dubbing & Clipping (12)](#subtitles-dubbing-clipping)
- [🤖 Agent Skills, MCP & CapCut/Jianying (6)](#agent-mcp-jianying)
- [💻 Programmatic Video & Open Editors (18)](#programmatic-and-editors)
- [🗣️ Digital Humans & Lip-Sync (6)](#digital-human-lipsync)
- [🔊 AI Voice, TTS & Cloning (15)](#audio-tts-voice)
- [🧠 Open-Weight Video Models (14)](#foundation-models)
- [🚀 Ready-to-Run Recipes (`recipes/`)](#-ready-to-run-recipes-recipes)
- [🛠️ Contributing](#️-contributing)

<a id="workflow-blueprints"></a>
## 🧩 Workflow Blueprints (End-to-End Combos)

> A single tool rarely covers an entire production pipeline. Here are 4 battle-tested **open-source stacks** chaining multiple projects together:

### 🎙️ Zero-Cost Talking-Head & Motion Cards

- **Best for**: Educators, commentary creators, and vertical talking-head channels
- **Hardware & Cost**: No GPU required (CPU / Apple Silicon) | 100% Free (local open-source)
- **Tool Chain**: [**FunClip**](https://github.com/modelscope/FunClip) → [**Remotion**](https://github.com/remotion-dev/remotion) → [**cutcli-cookbook**](https://github.com/xuliang2024/cutcli-cookbook)
- **How it flows**: 1) Transcribe and trim silences with FunClip; 2) Render crisp data cards and kinetic captions via Remotion; 3) Assemble everything into an editable CapCut/Jianying draft using cutcli-cookbook.

### 🌍 No-GPU Video Translation & Voice Dubbing

- **Best for**: Bilingual course translators, podcast repurposing, and global creators
- **Hardware & Cost**: CPU friendly (8GB VRAM for speedup) | Free tools + low-cost LLM API
- **Tool Chain**: [**VideoLingo**](https://github.com/Huanshere/VideoLingo) → [**Fish Speech**](https://github.com/fishaudio/fish-speech) → [**pyVideoTrans**](https://github.com/jianchang512/pyvideotrans)
- **How it flows**: 1) Run word-level alignment and semantic translation in VideoLingo; 2) Clone natural voiceovers with Fish Speech; 3) Use pyVideoTrans for high-volume batch subtitling and dubbing.

### ⚡ No-GPU Script-to-Short Factory

- **Best for**: Beginners without GPUs, faceless channels, and movie-recap workflows
- **Hardware & Cost**: No GPU required (Docker / API) | Ultra-low cost (free stock + free TTS + LLM API)
- **Tool Chain**: [**MoneyPrinterTurbo**](https://github.com/harry0703/MoneyPrinterTurbo) → [**NarratoAI**](https://github.com/linyqh/NarratoAI) → [**Kokoro-82M**](https://github.com/hexgrad/kokoro)
- **How it flows**: 1) Spin up faceless shorts from a topic using MoneyPrinterTurbo; 2) Automate movie recaps via NarratoAI; 3) Plug in lightweight Kokoro-82M for fast offline CPU voiceovers.

### 🎞️ Local GPU AI Micro-Drama Pipeline

- **Best for**: AI micro-drama creators and self-hosters with 12GB–24GB+ GPUs
- **Hardware & Cost**: 12GB–24GB+ VRAM recommended | Free local inference (zero cloud credits)
- **Tool Chain**: [**ComfyUI-VideoHelperSuite**](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) → [**Wan2.1**](https://github.com/Wan-Video/Wan2.1) → [**CosyVoice**](https://github.com/QwenAudio/CosyVoice) → [**LivePortrait**](https://github.com/KwaiVGI/LivePortrait)
- **How it flows**: 1) Generate scene clips in ComfyUI with VideoHelperSuite + Wan2.1/LTX-Video; 2) Synthesize emotional character dialogue via CosyVoice; 3) Drive facial expressions and lip-sync with LivePortrait/MuseTalk.

### ✨ Post-Gen Polish: Restore → Relight → Stitch → CapCut/Jianying

- **Best for**: Creators fixing post-generation artifacts, mismatched lighting, and jarring clip transitions
- **Hardware & Cost**: 8GB–16GB+ VRAM recommended (ComfyUI + CapCut/NLE) | 100% Free (local open-source)
- **Tool Chain**: [**CodeFormer**](https://github.com/sczhou/CodeFormer) → [**Light-A-Video**](https://github.com/bcmi/Light-A-Video) → [**ComfyUI-Frame-Interpolation**](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) → [**Video2X**](https://github.com/k4yt3x/video2x) → [**pyJianYingDraft**](https://github.com/GuanYixuan/pyJianYingDraft)
- **How it flows**: 1) Fix facial/detail artifacts with CodeFormer; 2) Unify lighting across clips using Light-A-Video or IC-Light; 3) Smoothly stitch and interpolate multi-clip transitions in ComfyUI with Frame-Interpolation + Video2X upscaling; 4) Export into an editable CapCut/Jianying draft via pyJianYingDraft or VectCutAPI for final cut.

<a id="short-video-automation"></a>
## 🎬 Script-to-Video Automation

_End-to-end pipelines turning a topic or script into voiced, captioned, publish-ready videos._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**MoneyPrinterTurbo**](https://github.com/harry0703/MoneyPrinterTurbo) ⭐151.1k | Generate vertical or horizontal short videos from a single topic with LLM scripts, stock footage, TTS, and subtitles. | No GPU required (API / CPU) | MP4 Video | Output only | [🚀 Recipe](./recipes/money-printer-turbo/README.md) |
| [**ShortGPT**](https://github.com/RayVentura/ShortGPT) ⭐8.3k | Experimental AI content-automation framework for building automated TikTok, Reels, and YouTube Shorts pipelines. | No GPU required (API / CPU) | MP4 Video | Output only | — |
| [**OpenReels**](https://github.com/tsensei/OpenReels) ⭐281 | Single Docker/CLI pipeline turning prompts into publish-ready shorts with live streaming progress in the browser. | No GPU required (API / Docker) | MP4 Video | Output only | — |
| [**NarratoAI**](https://github.com/linyqh/NarratoAI) ⭐12.3k | All-in-one AI video commentary and movie-recap pipeline covering visual understanding, scripting, clipping, and voiceover. | No GPU required (Multimodal API) | MP4 Video | Output only | — |
| [**StoryFlicks**](https://github.com/alecm20/story-flicks) ⭐2.6k | One-click AI story video generator chaining LLMs (DeepSeek/OpenAI/Ollama), image generation, multilingual TTS, and captions via Docker. | No GPU required (API / Docker) | MP4 Story Video | Output only | — |
| [**StoryDiffusion**](https://github.com/HVision-NKU/StoryDiffusion) ⭐6.5k | Consistent self-attention framework for long-range comic storyboards and character-consistent story video generation. | 12GB–16GB+ VRAM recommended | Consistent Storyboards / MP4 | 🧩 ComfyUI | — |

<a id="subtitles-dubbing-clipping"></a>
## 🎙️ Subtitles, Dubbing & Clipping

_Precision subtitle generation, multilingual dubbing, silence removal, and smart highlight clipping._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**VideoLingo**](https://github.com/Huanshere/VideoLingo) ⭐19.9k | Netflix-level automated video subtitle translation and dubbing pipeline with word-level alignment and voice cloning. | CPU or 8GB+ VRAM recommended | Bilingual Subs / Dubbed MP4 | 🎞️ NLE/Timeline | [🚀 Recipe](./recipes/videolingo-quick-start/README.md) |
| [**pyVideoTrans**](https://github.com/jianchang512/pyvideotrans) ⭐20.2k | Desktop-friendly open-source tool for batch video speech recognition, translation, voiceover dubbing, and subtitle burning. | No GPU required (CPU / GPU supported) | Dubbed MP4 / SRT | 🎞️ NLE/Timeline | — |
| [**FunClip**](https://github.com/modelscope/FunClip) ⭐6.7k | Alibaba FunASR-powered video clipper with accurate Chinese/English ASR, speaker diarization, and LLM highlight extraction. | CPU or 8GB VRAM | Clipped MP4 / SRT | 🎞️ NLE/Timeline | — |
| [**ai-video-editor**](https://github.com/ChinmayBhattt/ai-video-editor) | Local AI video-editing toolkit using faster-whisper and FFmpeg for automated silence/mistake removal and synced captions. | No GPU required (CPU / Apple Silicon) | Edited MP4 | Output only | — |
| [**VideoCaptioner（卡卡字幕助手）**](https://github.com/WEIFENG2333/VideoCaptioner) ⭐16.9k | LLM-powered smart subtitle desktop tool automating speech recognition, semantic segmentation, correction, translation, and stylish subtitle burn-in. | No GPU required (CPU / API / GPU) | ASS / SRT Subtitles / Burned MP4 | 🎞️ NLE/Timeline | [🚀 Recipe](./recipes/video-captioner/README.md) |
| [**OpenCreator (原 KrillinAI)**](https://github.com/krillinai/OpenCreator) ⭐15.2k | Automated AI video translation, voice cloning, dubbing, and multi-platform localization workspace supporting 120+ languages. | No GPU required (CPU / Docker / API) | Localized MP4 / Subtitles | Output only | — |
| [**Auto-Editor**](https://github.com/WyattBlue/auto-editor) ⭐6.7k | Fast CLI tool that automatically removes silent or inactive sections from video/audio and exports timelines for Premiere, DaVinci, and Final Cut. | No GPU required (fast CPU CLI) | Edited MP4 / NLE Timeline | 🎞️ NLE/Timeline | — |
| [**WhisperX**](https://github.com/m-bain/whisperX) ⭐27.2k | Fast automatic speech recognition with word-level timestamp alignment and speaker diarization—essential for kinetic captions and multi-speaker editing. | CPU or 4–8GB VRAM for ultra-fast inference | Word-Level JSON / SRT / VTT | 🎞️ NLE/Timeline | — |
| [**yt-dlp**](https://github.com/yt-dlp/yt-dlp) ⭐219.0k | Feature-rich CLI media and subtitle downloader supporting 1,000+ sites—the standard ingestion tool for AI video repurposing and dubbing pipelines. | No GPU required (CLI) | MP4 / Audio / Subtitles | Output only | — |
| [**BiliNote**](https://github.com/JefferyHcool/BiliNote) ⭐8.0k | Open-source AI video note-taking and breakdown tool extracting transcripts, structured LLM summaries, and timestamped screenshots from Bilibili, YouTube, or local clips. | No GPU required (CPU / API / Docker) | Timestamped Markdown Notes & Screenshots | Output only | — |
| [**WhisperLiveKit**](https://github.com/QuentinFuxa/WhisperLiveKit) ⭐11.5k | Local real-time streaming speech-to-text toolkit with ultra-low-latency live captions, speaker diarization, and real-time translation. | CPU or 4GB+ VRAM / Apple Silicon | Live Captions / SRT Subtitles | 🎞️ NLE/Timeline | — |
| [**Faster-Whisper**](https://github.com/SYSTRAN/faster-whisper) ⭐28.0k | CTranslate2 reimplementation of OpenAI Whisper running up to 4x faster with half the memory—the go-to ASR engine behind most open-source subtitle pipelines. | No GPU required (fast CPU / INT8 inference) | Timestamped Transcripts / Subtitles | 🎞️ NLE/Timeline | — |

<a id="agent-mcp-jianying"></a>
## 🤖 Agent Skills, MCP & CapCut/Jianying

_MCP servers, agent skills, and CLI toolkits letting AI coding agents edit timelines or build editable drafts._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**OpenMontage**](https://github.com/OpenMontageInc/OpenMontage) ⭐91.5k | Open-source agentic video production system packed with pipelines and agent skills for Claude Code, Cursor, and Copilot. | No GPU required (Agent + API) | MP4 / Pipeline Project | Output only | — |
| [**mcp-video**](https://github.com/inematds/mcp-video) ⭐5 | Guardrailed MCP server, Python library, and CLI exposing ~100+ structured FFmpeg, subtitle, audio, and QA video tools. | No GPU required (local FFmpeg) | Processed MP4 / Assets | Output only | — |
| [**cutcli-cookbook**](https://github.com/xuliang2024/cutcli-cookbook) ⭐189 | Cookbook, JSON templates, and CLI toolkit enabling AI agents to programmatically build editable CapCut / Jianying drafts. | No GPU required (requires CapCut/Jianying) | Editable CapCut / Jianying Draft | ✂️ CapCut/Jianying / 🎞️ NLE/Timeline | — |
| [**InsightCut**](https://github.com/SkyNotSilent/insightcut-jianying-image-video) ⭐114 | Local-first AI video workbench covering script-to-storyboard, TTS, image-to-video, captions, and Jianying draft export. | No GPU required (Cloud APIs) | Jianying Draft / MP4 | ✂️ CapCut/Jianying / 🎞️ NLE/Timeline | — |
| [**pyJianYingDraft**](https://github.com/GuanYixuan/pyJianYingDraft) ⭐5.4k | Lightweight Python library for programmatically building editable Jianying/CapCut drafts with multi-track media, subtitles, keyframes, and effects. | No GPU required (requires Jianying/CapCut) | Editable Jianying Draft | ✂️ CapCut/Jianying / 🎞️ NLE/Timeline | — |
| [**VectCutAPI**](https://github.com/sun-guannan/VectCutAPI) ⭐2.4k | Open-source programmatic API and MCP server for CapCut/Jianying draft automation, letting AI agents assemble multi-track timelines, captions, and effects. | No GPU required (requires CapCut/Jianying) | Editable CapCut / Jianying Draft | ✂️ CapCut/Jianying / 🎞️ NLE/Timeline | — |

<a id="programmatic-and-editors"></a>
## 💻 Programmatic Video & Open Editors

_Code-driven motion graphics frameworks, open-source video editors, and ComfyUI video workflow suites._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Remotion**](https://github.com/remotion-dev/remotion) ⭐82.0k | The industry-standard React framework for programmatic, frame-accurate motion graphics—ideal for AI-coded product demos. | No GPU required (Node.js + Chromium) | MP4 / WebM / GIF | 🎞️ NLE/Timeline | [🚀 Recipe](./recipes/remotion-starter/README.md) |
| [**OpenCut**](https://github.com/OpenCut-app/OpenCut) ⭐101.2k | Free, open-source, privacy-first alternative to CapCut with multi-track timeline editing and zero watermarks. | No GPU required (Web / Desktop) | MP4 / Project File | 🎞️ NLE/Timeline | — |
| [**ComfyUI-VideoHelperSuite**](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) ⭐2.0k | Essential ComfyUI custom nodes for loading, batching, manipulating, and combining video frames and audio tracks. | Requires ComfyUI (12GB+ VRAM recommended) | MP4 / GIF / Image Sequence | 🧩 ComfyUI | — |
| [**ComfyUI-WanVideoWrapper**](https://github.com/kijai/ComfyUI-WanVideoWrapper) ⭐6.9k | De-facto ComfyUI custom node wrapper for running Wan2.1/2.2 and SkyReels-V2 video models with quantization and memory optimizations. | Requires ComfyUI (12GB+ VRAM recommended) | MP4 Video Clip / ComfyUI Workflow | 🧩 ComfyUI | — |
| [**LosslessCut**](https://github.com/mifi/lossless-cut) ⭐47.7k | Cross-platform FFmpeg-powered GUI Swiss Army knife for ultra-fast lossless trimming, cutting, merging, and track extraction without re-encoding. | No GPU required (Win / macOS / Linux) | Lossless MP4 / Media Tracks | 🎞️ NLE/Timeline | — |
| [**Video2X**](https://github.com/k4yt3x/video2x) ⭐23.3k | Open-source machine-learning video super-resolution and frame interpolation framework—ideal for upscaling 480p/720p AI clips to crisp 1080p/4K. | 4GB–8GB+ VRAM recommended (Vulkan / CUDA / Docker) | Upscaled / Interpolated HD MP4 | Output only | — |
| [**Manim (Community)**](https://github.com/ManimCommunity/manim) ⭐45.1k | Community-maintained Python animation engine behind 3Blue1Brown—widely paired with AI coding agents to generate math, tech, and explainer videos. | No GPU required (CPU / Python) | High-Precision MP4 / GIF | Output only | — |
| [**MoviePy**](https://github.com/Zulko/moviepy) ⭐15.4k | Popular Python library for programmatic video editing, compositing, captions, and audio mixing—widely used as the assembly layer in AI video pipelines. | No GPU required (Python + FFmpeg) | MP4 / GIF Video | 🎞️ NLE/Timeline | — |
| [**ComfyUI-LTXVideo**](https://github.com/Lightricks/ComfyUI-LTXVideo) ⭐4.4k | Official ComfyUI custom nodes by Lightricks for LTX-Video—supporting fast T2V/I2V, keyframe conditioning, and interactive storyboard workflows. | Requires ComfyUI (12GB+ VRAM recommended) | MP4 Video Clip / ComfyUI Workflow | 🧩 ComfyUI | — |
| [**IC-Light**](https://github.com/lllyasviel/IC-Light) ⭐8.6k | Precision relighting and illumination-consistency model by lllyasviel (text or background conditioned), widely used in ComfyUI post-production. | 8GB+ VRAM recommended | Relit Frames / Images | 🧩 ComfyUI | — |
| [**Light-A-Video**](https://github.com/bcmi/Light-A-Video) ⭐538 | Training-free zero-shot video relighting framework using progressive light fusion for temporally consistent illumination across clips. | 12GB–16GB+ VRAM recommended | Relit Consistent MP4 | 🧩 ComfyUI | — |
| [**CodeFormer**](https://github.com/sczhou/CodeFormer) ⭐18.3k | Transformer-based blind face and video restoration framework for fixing AI-generated facial artifacts, blur, and compression degradation. | 6GB–8GB+ VRAM recommended (CPU supported) | Restored HD MP4 / Frames | 🧩 ComfyUI | — |
| [**ComfyUI-Frame-Interpolation**](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) ⭐1.1k | Essential ComfyUI node suite integrating RIFE, FILM, and more for smooth frame interpolation and seamless multi-clip stitching. | Requires ComfyUI (8GB+ VRAM recommended) | Interpolated MP4 / ComfyUI Flow | 🧩 ComfyUI | — |
| [**RobustVideoMatting**](https://github.com/PeterL1n/RobustVideoMatting) ⭐9.8k | Real-time green-screen-free video portrait matting engine outputting clean alpha foregrounds—ideal for placing speakers in front of motion graphics and charts. | 4GB+ VRAM real-time / ONNX & CoreML supported | Alpha Foreground / Matte Sequence | 🧩 ComfyUI / 🎞️ NLE/Timeline | — |
| [**HyperFrames**](https://github.com/heygen-com/hyperframes) ⭐115.3k | HeyGen's open-source programmatic HTML/GSAP video framework and visual studio supporting multi-track timelines, keyframes, color grading, and AI agent workflows. | No GPU required (Node.js + Browser rendering) | MP4 Video / Editable Studio Project | 🎞️ NLE/Timeline | — |
| [**Real-ESRGAN**](https://github.com/xinntao/Real-ESRGAN) ⭐38.6k | Industry-standard open-source blind super-resolution and restoration toolkit for upscaling and de-artifacting both realistic and anime AI video clips. | 4GB+ VRAM (NCNN/Vulkan cross-platform supported) | Upscaled HD MP4 / Frames | 🧩 ComfyUI / 🎞️ NLE/Timeline | — |
| [**Practical-RIFE**](https://github.com/hzwer/Practical-RIFE) ⭐1.1k | Official practical engineering implementation of RIFE real-time video frame interpolation—smoothly boosts 16–24fps AI clips to 60fps. | 4GB–8GB+ VRAM for fast inference | High-FPS Smooth MP4 | 🧩 ComfyUI / 🎞️ NLE/Timeline | — |
| [**ComfyUI**](https://github.com/Comfy-Org/ComfyUI) ⭐154.4k | The flagship open-source node-based workflow engine for AI image and video production, powering Wan2.2, HunyuanVideo, LTX-Video, relighting, and restoration pipelines. | 8GB–24GB+ VRAM recommended (Apple Silicon / CPU supported) | MP4 / Frames / Reusable JSON Workflow | 🧩 ComfyUI / 🎞️ NLE/Timeline | — |

<a id="digital-human-lipsync"></a>
## 🗣️ Digital Humans & Lip-Sync

_Portrait animation and real-time audio-driven lip-synchronization for talking-head avatars._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**LivePortrait**](https://github.com/KwaiVGI/LivePortrait) ⭐19.9k | Efficient portrait animation framework by Kwai with precise stitching, eye/lip retargeting, and fast inference. | 8GB+ VRAM recommended (Apple Silicon supported) | MP4 Video | 🧩 ComfyUI | — |
| [**MuseTalk**](https://github.com/TMElyralab/MuseTalk) ⭐7.4k | Real-time high-quality lip-synchronization model supporting multilingual audio-driven talking heads. | 8GB–12GB+ VRAM recommended | MP4 Video | 🧩 ComfyUI | — |
| [**EchoMimicV2**](https://github.com/antgroup/echomimic_v2) ⭐4.7k | Ant Group's open-source audio-driven half-body portrait animation model generating synced lip movements, facial expressions, and hand gestures. | 12GB+ VRAM recommended | MP4 Talking Avatar | 🧩 ComfyUI | — |
| [**LatentSync**](https://github.com/bytedance/LatentSync) ⭐6.5k | ByteDance's end-to-end audio-conditioned latent diffusion framework for crisp, high-resolution video lip-synchronization. | 8GB–12GB+ VRAM recommended | Lip-Synced MP4 | 🧩 ComfyUI | — |
| [**HunyuanVideo-Avatar**](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar) ⭐2.2k | Tencent's audio-driven high-fidelity digital human model supporting multi-character dialogue, emotion control, and strong identity consistency. | 16GB–24GB+ VRAM recommended (TeaCache supported) | High-Fidelity Avatar MP4 | Output only | — |
| [**InfiniteTalk**](https://github.com/MeiGen-AI/InfiniteTalk) ⭐8.6k | Unlimited-length audio-driven talking video framework with accurate lip-sync and consistent expressions and body motion for long-form content. | 16GB–24GB+ VRAM recommended (quantized / ComfyUI) | Long-Form Talking Avatar MP4 | 🧩 ComfyUI | — |

<a id="audio-tts-voice"></a>
## 🔊 AI Voice, TTS & Cloning

_Great audio makes great video. Open-source neural TTS, emotional speech synthesis, and voice cloning models._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Fish Speech**](https://github.com/fishaudio/fish-speech) ⭐34.4k | State-of-the-art open-source multilingual TTS and zero-shot voice cloning framework with highly natural prosody. | 8GB+ VRAM recommended (Apple Silicon / CPU supported) | WAV / MP3 Audio | Output only | — |
| [**CosyVoice**](https://github.com/QwenAudio/CosyVoice) ⭐25.0k | Alibaba's multilingual speech generation model supporting zero-shot cloning, cross-lingual synthesis, and emotion/dialect instructions. | 8GB+ VRAM recommended | WAV Audio | Output only | — |
| [**F5-TTS**](https://github.com/SWivid/F5-TTS) ⭐15.8k | Fast non-autoregressive flow-matching DiT text-to-speech model delivering crisp zero-shot voice cloning. | 6GB–8GB+ VRAM recommended (CPU supported) | WAV Audio | Output only | — |
| [**GPT-SoVITS**](https://github.com/RVC-Boss/GPT-SoVITS) ⭐364 | Community-favorite few-shot voice cloning and TTS WebUI capable of realistic voice replication from just 1 minute of audio. | 6GB–8GB+ VRAM recommended (CPU inference supported) | WAV Audio / Custom Voice Model | Output only | — |
| [**Kokoro-82M**](https://github.com/hexgrad/kokoro) ⭐11.1k | Ultra-lightweight 82M-parameter open-weight TTS model generating fast, studio-like speech even on plain CPUs. | No GPU required (fast CPU inference) | WAV Audio | Output only | — |
| [**Chatterbox**](https://github.com/resemble-ai/chatterbox) ⭐29.3k | Production-grade MIT-licensed open-source multilingual TTS and zero-shot voice cloning model featuring emotion exaggeration controls. | 6GB–8GB+ VRAM recommended (Apple Silicon / CPU supported) | WAV Audio | Output only | — |
| [**Dia TTS**](https://github.com/nari-labs/dia) ⭐19.4k | Nari Labs' 1.6B open-weight TTS model generating ultra-realistic multi-speaker dialogue in a single pass with non-verbal cues like laughter and sighs. | 8GB–10GB+ VRAM recommended | Multi-Speaker WAV Audio | Output only | — |
| [**Orpheus-TTS**](https://github.com/canopyai/Orpheus-TTS) ⭐6.4k | Llama-3B-based open-source emotive TTS and zero-shot voice cloning system with streaming low-latency inference and expressive tags. | 8GB–12GB+ VRAM recommended | Emotive WAV Audio | Output only | — |
| [**ACE-Step 1.5**](https://github.com/ACE-Music/ACE-Step-1.5) ⭐16.8k | Open-source music generation foundation model co-developed by ACE Studio and StepFun—ideal for generating royalty-free BGM and soundtracks locally. | 8GB–12GB+ VRAM recommended | Royalty-Free BGM / Song WAV | Output only | — |
| [**MMAudio**](https://github.com/hkchengrex/MMAudio) ⭐2.5k | CVPR 2025 video-to-audio model that generates tightly synchronized sound effects and ambience for silent AI-generated clips. | 6GB–8GB+ VRAM recommended | Synced SFX WAV / MP4 | 🧩 ComfyUI | — |
| [**IndexTTS**](https://github.com/index-tts/index-tts) ⭐25.7k | Industrial-grade zero-shot TTS and voice cloning system by Bilibili/IndexTeam featuring decoupled emotion/timbre control and precise duration control. | 8GB+ VRAM recommended | Natural WAV Voiceover | Output only | — |
| [**VoxCPM**](https://github.com/OpenBMB/VoxCPM) ⭐45.0k | OpenBMB's tokenizer-free multilingual TTS and voice cloning model supporting 48kHz studio-quality audio and natural-language Voice Design. | 8GB+ VRAM recommended | 48kHz Studio WAV Audio | Output only | — |
| [**HunyuanVideo-Foley**](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) ⭐1.1k | Tencent Hunyuan's end-to-end Text-Video-to-Audio diffusion framework generating high-fidelity Foley SFX tightly synced with video dynamics. | 12GB–16GB+ VRAM recommended | Synced Foley WAV / MP4 | 🧩 ComfyUI | — |
| [**Demucs**](https://github.com/facebookresearch/demucs) ⭐10.5k | Meta's high-accuracy music and vocal source separation model—essential for cleanly removing original dialogue while preserving BGM and SFX during video dubbing. | CPU or 4GB+ VRAM for fast inference | Isolated Vocals / Accompaniment WAV | 🎞️ NLE/Timeline | — |
| [**Ultimate Vocal Remover (UVR)**](https://github.com/Anjok07/ultimatevocalremovergui) ⭐28.5k | Top-rated GUI & CLI audio source separation suite integrating Mel-Band Roformer, BS-Roformer, and SCNet—ideal for vocal isolation, de-reverb, and video dubbing. | CPU or 4–8GB+ VRAM for fast separation | Clean Vocals / Instrumental WAV | 🎞️ NLE/Timeline | — |

<a id="foundation-models"></a>
## 🧠 Open-Weight Video Models

_Open-weight text-to-video and image-to-video foundation models for self-hosting and fine-tuning._

| Project | Summary | Hardware | Output | Secondary Edit | Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Wan2.1**](https://github.com/Wan-Video/Wan2.1) ⭐17.8k | Alibaba's flagship open-weight video foundation models (1.3B consumer GPU to 14B) with strong physics and bilingual text rendering. | 8GB+ VRAM (1.3B) / 24GB+ (14B) | MP4 Video Clip | 🧩 ComfyUI | — |
| [**HunyuanVideo**](https://github.com/Tencent-Hunyuan/HunyuanVideo) ⭐13.0k | Tencent's large-scale open-weight video generation model known for cinematic visual quality and wide ComfyUI adoption. | 24GB+ VRAM (12–16GB quantized) | MP4 Video Clip | 🧩 ComfyUI | — |
| [**LTX-Video**](https://github.com/Lightricks/LTX-Video) ⭐11.9k | Lightricks' ultra-fast DiT-based video generation model capable of faster-than-real-time rendering for rapid iteration. | 12GB+ VRAM | MP4 Video Clip | 🧩 ComfyUI | — |
| [**CogVideoX**](https://github.com/zai-org/CogVideo) ⭐13.4k | Zhipu AI's open-source diffusion transformer models for text-to-video and image-to-video with full fine-tuning scripts. | 12GB–24GB+ VRAM | MP4 Video Clip | 🧩 ComfyUI | — |
| [**Open-Sora**](https://github.com/hpcaitech/Open-Sora) ⭐30.0k | Full-stack open-source video generation initiative providing data pipelines, training code, and model checkpoints. | 24GB+ VRAM recommended | MP4 Video Clip | Output only | — |
| [**FramePack**](https://github.com/lllyasviel/FramePack) ⭐17.6k | Memory-efficient video diffusion framework by lllyasviel enabling 13B-class video generation on consumer GPUs with as little as 6GB VRAM. | As low as 6GB VRAM (consumer laptops) | MP4 Video Clip | 🧩 ComfyUI | — |
| [**SkyReels-V2**](https://github.com/SkyworkAI/SkyReels-V2) ⭐7.9k | Open-source infinite-length film-generative video model built on Diffusion Forcing, supporting storyboarding and camera control. | 16GB–24GB+ VRAM recommended | MP4 Long Video Clip | 🧩 ComfyUI | — |
| [**Wan2.2**](https://github.com/Wan-Video/Wan2.2) ⭐21.2k | Alibaba's next-gen MoE open-weight video model suite (5B TI2V to 27B MoE) supporting cinematic generation, audio-driven video, and character animation. | 12–24GB VRAM (5B) / 24GB+ (MoE) | 720p MP4 Video Clip | 🧩 ComfyUI | — |
| [**Step-Video-T2V**](https://github.com/stepfun-ai/Step-Video-T2V) ⭐3.2k | StepFun's 30B-parameter MIT-licensed bilingual text-to-video model capable of generating up to 204 frames with strong motion coherence. | High-VRAM / Multi-GPU recommended | Long-Clip MP4 Video | Output only | — |
| [**VACE**](https://github.com/ali-vilab/VACE) ⭐4.1k | Alibaba's all-in-one open-source video creation and editing model supporting reference-to-video, masked inpainting, V2V editing, and motion control. | 16GB–24GB+ VRAM recommended (ComfyUI supported) | Edited / Generated MP4 | 🧩 ComfyUI | — |
| [**HunyuanVideo-1.5**](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) ⭐4.7k | Tencent's lightweight 8.3B T2V/I2V foundation model optimized with SSTA attention and step distillation for consumer single-GPU inference and LoRA fine-tuning. | 16GB–24GB VRAM recommended (consumer GPU friendly) | HD MP4 Video Clip | 🧩 ComfyUI | — |
| [**LongCat-Video**](https://github.com/meituan-longcat/LongCat-Video) ⭐10.0k | Meituan's unified foundational video generation framework covering text-to-video, image-to-video, long-form continuation, and interactive video. | 16GB–24GB+ VRAM recommended | Long / Interactive MP4 Clip | 🧩 ComfyUI | — |
| [**SkyReels-A2**](https://github.com/SkyworkAI/SkyReels-A2) ⭐715 | Skywork AI's open-source Elements-to-Video (E2V) diffusion transformer framework for composing multiple characters, objects, and scenes consistently. | 16GB–24GB+ VRAM recommended | Multi-Element Composed MP4 | 🧩 ComfyUI | — |
| [**LTX-2**](https://github.com/Lightricks/LTX-2) ⭐10.9k | Lightricks' next-gen open-weight DiT audio-video foundation model generating multi-shot high-resolution video with native synchronized audio in a single pass. | 16GB–24GB+ VRAM recommended (quantized supported) | Native Audio-Video Synced MP4 | 🧩 ComfyUI | — |

---

## 🚀 Ready-to-Run Recipes (`recipes/`)

Tested setup guides, Docker commands, and troubleshooting notes for popular tools:

- [MoneyPrinterTurbo Quick Start](./recipes/money-printer-turbo/README.md)
- [Remotion Starter Guide](./recipes/remotion-starter/README.md)
- [VideoLingo Quick Deployment](./recipes/videolingo-quick-start/README.md)
- [VideoCaptioner Quick Start & Tips](./recipes/video-captioner/README.md)

## 🛠️ Contributing

This repository is driven by a single source of truth (`data/projects.json`):

1. Fork this repo and add your entry or workflow blueprint to `data/projects.json`.
2. Run `python3 scripts/build_readme.py` to regenerate both READMEs and the web catalog data.
3. Open a Pull Request! See [CONTRIBUTING.md](./CONTRIBUTING.md) for details.

---

If this hub saves you hours of setup and research, please consider giving it a ⭐ **Star**!
