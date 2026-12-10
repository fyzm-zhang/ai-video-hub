# 🎬 AI Video Hub — Ready-to-Run Open-Source AI Video Toolkit

> More than just another link dump. Curated by **real creation workflows** with a **hardware / cost / output comparison matrix**, **ready-to-run recipes (`recipes/`)**, and an **interactive filterable web catalog**.

**English** | [简体中文](./README.zh-CN.md) | [🌐 Interactive Web Catalog](https://fyzm-zhang.github.io/ai-video-hub/) | [🤝 Contributing](./CONTRIBUTING.md)

![Projects](https://img.shields.io/badge/Curated_Projects-22-blue?style=flat-square) ![License](https://img.shields.io/badge/License-MIT-green?style=flat-square) ![Updated](https://img.shields.io/badge/Updated-2026-12-10-orange?style=flat-square)

---

## 🧭 Quick Picker

| What do you want to build? | Top Picks | Hardware |
| :--- | :--- | :--- |
| One-click short videos from a topic (no GPU) | **MoneyPrinterTurbo** / **ShortGPT** / **OpenReels** | No GPU (API / CPU) |
| High-quality video translation, subtitles & dubbing | **VideoLingo** / **pyVideoTrans** | CPU or 8GB VRAM |
| Let Claude Code / Cursor edit videos or CapCut drafts | **OpenMontage** / **mcp-video** / **cutcli-cookbook** | No GPU |
| Code-driven product launch & motion graphics videos | **Remotion** | No GPU |
| Self-hosted local video generation on your own GPU | **Wan2.1** / **LTX-Video** / **HunyuanVideo** | 8GB–24GB+ VRAM |

## 📚 Categories

- [🎬 Script-to-Video Automation (4)](#short-video-automation)
- [🎙️ Subtitles, Dubbing & Clipping (4)](#subtitles-dubbing-clipping)
- [🤖 Agent Skills, MCP & CapCut/Jianying (4)](#agent-mcp-jianying)
- [💻 Programmatic Video & Open Editors (3)](#programmatic-and-editors)
- [🗣️ Digital Humans & Lip-Sync (2)](#digital-human-lipsync)
- [🧠 Open-Weight Video Models (5)](#foundation-models)
- [🚀 Ready-to-Run Recipes (`recipes/`)](#-ready-to-run-recipes-recipes)
- [🛠️ Contributing](#️-contributing)

<a id="short-video-automation"></a>
## 🎬 Script-to-Video Automation

_End-to-end pipelines turning a topic or script into voiced, captioned, publish-ready videos._

| Project | Summary | Hardware | Output | Recipe |
| :--- | :--- | :--- | :--- | :--- |
| [**MoneyPrinterTurbo**](https://github.com/harry0703/MoneyPrinterTurbo) ⭐148.7k | Generate vertical or horizontal short videos from a single topic with LLM scripts, stock footage, TTS, and subtitles. | No GPU required (API / CPU) | MP4 Video | [🚀 Recipe](./recipes/money-printer-turbo/README.md) |
| [**ShortGPT**](https://github.com/RayVentura/ShortGPT) ⭐8.3k | Experimental AI content-automation framework for building automated TikTok, Reels, and YouTube Shorts pipelines. | No GPU required (API / CPU) | MP4 Video | — |
| [**OpenReels**](https://github.com/tsensei/OpenReels) ⭐266 | Single Docker/CLI pipeline turning prompts into publish-ready shorts with live streaming progress in the browser. | No GPU required (API / Docker) | MP4 Video | — |
| [**NarratoAI**](https://github.com/linyqh/NarratoAI) ⭐12.1k | All-in-one AI video commentary and movie-recap pipeline covering visual understanding, scripting, clipping, and voiceover. | No GPU required (Multimodal API) | MP4 Video | — |

<a id="subtitles-dubbing-clipping"></a>
## 🎙️ Subtitles, Dubbing & Clipping

_Precision subtitle generation, multilingual dubbing, silence removal, and smart highlight clipping._

| Project | Summary | Hardware | Output | Recipe |
| :--- | :--- | :--- | :--- | :--- |
| [**VideoLingo**](https://github.com/Huanshere/VideoLingo) ⭐19.6k | Netflix-level automated video subtitle translation and dubbing pipeline with word-level alignment and voice cloning. | CPU or 8GB+ VRAM recommended | Bilingual Subs / Dubbed MP4 | [🚀 Recipe](./recipes/videolingo-quick-start/README.md) |
| [**pyVideoTrans**](https://github.com/jianchang512/pyvideotrans) ⭐20.0k | Desktop-friendly open-source tool for batch video speech recognition, translation, voiceover dubbing, and subtitle burning. | No GPU required (CPU / GPU supported) | Dubbed MP4 / SRT | — |
| [**FunClip**](https://github.com/modelscope/FunClip) ⭐6.7k | Alibaba FunASR-powered video clipper with accurate Chinese/English ASR, speaker diarization, and LLM highlight extraction. | CPU or 8GB VRAM | Clipped MP4 / SRT | — |
| [**ai-video-editor**](https://github.com/ChinmayBhattt/ai-video-editor) | Local AI video-editing toolkit using faster-whisper and FFmpeg for automated silence/mistake removal and synced captions. | No GPU required (CPU / Apple Silicon) | Edited MP4 | — |

<a id="agent-mcp-jianying"></a>
## 🤖 Agent Skills, MCP & CapCut/Jianying

_MCP servers, agent skills, and CLI toolkits letting AI coding agents edit timelines or build editable drafts._

| Project | Summary | Hardware | Output | Recipe |
| :--- | :--- | :--- | :--- | :--- |
| [**OpenMontage**](https://github.com/OpenMontageInc/OpenMontage) ⭐86.8k | Open-source agentic video production system packed with pipelines and agent skills for Claude Code, Cursor, and Copilot. | No GPU required (Agent + API) | MP4 / Pipeline Project | — |
| [**mcp-video**](https://github.com/inematds/mcp-video) ⭐4 | Guardrailed MCP server, Python library, and CLI exposing ~100+ structured FFmpeg, subtitle, audio, and QA video tools. | No GPU required (local FFmpeg) | Processed MP4 / Assets | — |
| [**cutcli-cookbook**](https://github.com/xuliang2024/cutcli-cookbook) ⭐206 | Cookbook, JSON templates, and CLI toolkit enabling AI agents to programmatically build editable CapCut / Jianying drafts. | No GPU required (requires CapCut/Jianying) | Editable CapCut / Jianying Draft | — |
| [**InsightCut**](https://github.com/SkyNotSilent/insightcut-jianying-image-video) ⭐126 | Local-first AI video workbench covering script-to-storyboard, TTS, image-to-video, captions, and Jianying draft export. | No GPU required (Cloud APIs) | Jianying Draft / MP4 | — |

<a id="programmatic-and-editors"></a>
## 💻 Programmatic Video & Open Editors

_Code-driven motion graphics frameworks, open-source video editors, and ComfyUI video workflow suites._

| Project | Summary | Hardware | Output | Recipe |
| :--- | :--- | :--- | :--- | :--- |
| [**Remotion**](https://github.com/remotion-dev/remotion) ⭐78.8k | The industry-standard React framework for programmatic, frame-accurate motion graphics—ideal for AI-coded product demos. | No GPU required (Node.js + Chromium) | MP4 / WebM / GIF | [🚀 Recipe](./recipes/remotion-starter/README.md) |
| [**OpenCut**](https://github.com/OpenCut-app/OpenCut) ⭐100.2k | Free, open-source, privacy-first alternative to CapCut with multi-track timeline editing and zero watermarks. | No GPU required (Web / Desktop) | MP4 / Project File | — |
| [**ComfyUI-VideoHelperSuite**](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) ⭐2.0k | Essential ComfyUI custom nodes for loading, batching, manipulating, and combining video frames and audio tracks. | Requires ComfyUI (12GB+ VRAM recommended) | MP4 / GIF / Image Sequence | — |

<a id="digital-human-lipsync"></a>
## 🗣️ Digital Humans & Lip-Sync

_Portrait animation and real-time audio-driven lip-synchronization for talking-head avatars._

| Project | Summary | Hardware | Output | Recipe |
| :--- | :--- | :--- | :--- | :--- |
| [**LivePortrait**](https://github.com/KwaiVGI/LivePortrait) ⭐19.7k | Efficient portrait animation framework by Kwai with precise stitching, eye/lip retargeting, and fast inference. | 8GB+ VRAM recommended (Apple Silicon supported) | MP4 Video | — |
| [**MuseTalk**](https://github.com/TMElyralab/MuseTalk) ⭐7.2k | Real-time high-quality lip-synchronization model supporting multilingual audio-driven talking heads. | 8GB–12GB+ VRAM recommended | MP4 Video | — |

<a id="foundation-models"></a>
## 🧠 Open-Weight Video Models

_Open-weight text-to-video and image-to-video foundation models for self-hosting and fine-tuning._

| Project | Summary | Hardware | Output | Recipe |
| :--- | :--- | :--- | :--- | :--- |
| [**Wan2.1**](https://github.com/Wan-Video/Wan2.1) ⭐17.6k | Alibaba's flagship open-weight video foundation models (1.3B consumer GPU to 14B) with strong physics and bilingual text rendering. | 8GB+ VRAM (1.3B) / 24GB+ (14B) | MP4 Video Clip | — |
| [**HunyuanVideo**](https://github.com/Tencent-Hunyuan/HunyuanVideo) ⭐12.9k | Tencent's large-scale open-weight video generation model known for cinematic visual quality and wide ComfyUI adoption. | 24GB+ VRAM (12–16GB quantized) | MP4 Video Clip | — |
| [**LTX-Video**](https://github.com/Lightricks/LTX-Video) ⭐11.7k | Lightricks' ultra-fast DiT-based video generation model capable of faster-than-real-time rendering for rapid iteration. | 12GB+ VRAM | MP4 Video Clip | — |
| [**CogVideoX**](https://github.com/THUDM/CogVideoX) | Zhipu AI's open-source diffusion transformer models for text-to-video and image-to-video with full fine-tuning scripts. | 12GB–24GB+ VRAM | MP4 Video Clip | — |
| [**Open-Sora**](https://github.com/hpcaitech/Open-Sora) ⭐30.0k | Full-stack open-source video generation initiative providing data pipelines, training code, and model checkpoints. | 24GB+ VRAM recommended | MP4 Video Clip | — |

---

## 🚀 Ready-to-Run Recipes (`recipes/`)

Tested setup guides, Docker commands, and troubleshooting notes for popular tools:

- [MoneyPrinterTurbo Quick Start](./recipes/money-printer-turbo/README.md)
- [Remotion Starter Guide](./recipes/remotion-starter/README.md)
- [VideoLingo Quick Deployment](./recipes/videolingo-quick-start/README.md)

## 🛠️ Contributing

This repository is driven by a single source of truth (`data/projects.json`):

1. Fork this repo and add your entry to `data/projects.json`.
2. Run `python3 scripts/build_readme.py` to regenerate both READMEs and the web catalog data.
3. Open a Pull Request! See [CONTRIBUTING.md](./CONTRIBUTING.md) for details.

---

If this hub saves you hours of setup and research, please consider giving it a ⭐ **Star**!
