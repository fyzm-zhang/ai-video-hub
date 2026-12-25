#!/usr/bin/env python3
"""
从 data/projects.json 自动生成：
1. README.md（英文主文档）
2. README.zh-CN.md（中文主文档）
3. docs/projects-data.js（供 GitHub Pages 与本地直接双击预览使用）
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "projects.json"
README_EN = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"
DOCS_DATA_JS = ROOT / "docs" / "projects-data.js"

ZH_SUPPORT_MAP = {
    "excellent": ("⭐⭐⭐ 极佳", "⭐⭐⭐ Excellent"),
    "good": ("⭐⭐ 良好", "⭐⭐ Good"),
    "basic": ("⭐ 基础", "⭐ Basic"),
}


def format_stars(stars):
    if stars is None:
        return "—"
    if stars >= 1000:
        return f"{stars / 1000:.1f}k"
    return str(stars)


def format_secondary_edit(sec: list[str] | None, lang: str = "zh") -> str:
    if not sec:
        return "仅成片/素材" if lang == "zh" else "Output only"
    labels_zh = {
        "comfyui": "🧩 ComfyUI",
        "jianying": "✂️ 剪映草稿",
        "nle": "🎞️ NLE/字幕轨",
    }
    labels_en = {
        "comfyui": "🧩 ComfyUI",
        "jianying": "✂️ CapCut/Jianying",
        "nle": "🎞️ NLE/Timeline",
    }
    mapping = labels_zh if lang == "zh" else labels_en
    return " / ".join(mapping.get(k, k) for k in sec)


def build_blueprints_zh(blueprints: list, project_map: dict) -> list[str]:
    if not blueprints:
        return []
    lines = [
        '<a id="workflow-blueprints"></a>',
        "## 🧩 真实组合拳方案（Workflow Blueprints）",
        "",
        "> 单个工具往往只能解决一个环节。下面整理了 4 套经过验证的**端到端开源组合拳**，帮你直接把多个项目串成完整生产线：",
        "",
    ]
    for bp in blueprints:
        tools_md = " → ".join(
            f"[**{project_map[pid]['name']}**]({project_map[pid]['url']})"
            if pid in project_map else f"**{pid}**"
            for pid in bp["project_ids"]
        )
        lines.extend([
            f"### {bp['icon']} {bp['title_zh']}",
            "",
            f"- **适用场景**：{bp['audience_zh']}",
            f"- **硬件与成本**：{bp['hardware_zh']} ｜ {bp['cost_zh']}",
            f"- **工具链路**：{tools_md}",
            f"- **落地步骤**：{bp['steps_zh']}",
            "",
        ])
    return lines


def build_blueprints_en(blueprints: list, project_map: dict) -> list[str]:
    if not blueprints:
        return []
    lines = [
        '<a id="workflow-blueprints"></a>',
        "## 🧩 Workflow Blueprints (End-to-End Combos)",
        "",
        "> A single tool rarely covers an entire production pipeline. Here are 4 battle-tested **open-source stacks** chaining multiple projects together:",
        "",
    ]
    for bp in blueprints:
        tools_md = " → ".join(
            f"[**{project_map[pid]['name']}**]({project_map[pid]['url']})"
            if pid in project_map else f"**{pid}**"
            for pid in bp["project_ids"]
        )
        lines.extend([
            f"### {bp['icon']} {bp['title_en']}",
            "",
            f"- **Best for**: {bp['audience_en']}",
            f"- **Hardware & Cost**: {bp['hardware_en']} | {bp['cost_en']}",
            f"- **Tool Chain**: {tools_md}",
            f"- **How it flows**: {bp['steps_en']}",
            "",
        ])
    return lines


def build_readme_zh(data: dict) -> str:
    categories = data["categories"]
    projects = data["projects"]
    blueprints = data.get("blueprints", [])
    project_map = {p["id"]: p for p in projects}
    updated = data["meta"].get("updated_at", "")

    lines = [
        "# 🎬 AI Video Hub — 场景化、开箱即用的开源 AI 视频工具箱",
        "",
        "> 告别只列链接、跑不起来的 Awesome List。按真实创作场景分类，提供 **硬件门槛 / 中文支持 / 输出形态对比矩阵**、**真实组合拳方案（Workflow Blueprints）**、**一键启动食谱 (`recipes/`)** 与 **交互式筛选网页**。",
        "",
        "[English](./README.md) | **简体中文** | [🌐 在线筛选导航页](https://fyzm-zhang.github.io/ai-video-hub/) | [🤝 推荐项目 / 贡献指南](./CONTRIBUTING.md)",
        "",
        f"![Projects](https://img.shields.io/badge/Curated_Projects-{len(projects)}-blue?style=flat-square) "
        f"![Blueprints](https://img.shields.io/badge/Workflow_Blueprints-{len(blueprints)}-purple?style=flat-square) "
        f"![License](https://img.shields.io/badge/License-MIT-green?style=flat-square) "
        f"![Updated](https://img.shields.io/badge/Updated-{updated}-orange?style=flat-square)",
        "",
        "---",
        "",
        "## 🧭 快速按需求选型",
        "",
        "| 你的需求 | 推荐首选 | 硬件门槛 |",
        "| :--- | :--- | :--- |",
        "| 我没有独立显卡，想输入文案一键生成短视频 | **MoneyPrinterTurbo** / **NarratoAI** | 无卡可用（API / CPU） |",
        "| 我想给海外视频做高质量双语字幕和配音 | **VideoLingo** / **pyVideoTrans** | CPU 或 8GB 显存 |",
        "| 我想克隆自己的声音或生成超自然中文配音 | **CosyVoice** / **Fish Speech** / **Kokoro-82M** | CPU 或 6GB~8GB 显存 |",
        "| 我想让 Cursor / Claude Code 直接帮我剪片、出剪映草稿 | **cutcli-cookbook** / **mcp-video** | 无卡可用 |",
        "| 我想用代码做高颜值产品宣传片 / 数据动效 | **Remotion** / **Manim** | 无卡可用 |",
        "| 生成后的素材需要修复、布光统一、多段衔接再进剪映 | **CodeFormer** + **Light-A-Video** + **ComfyUI-Frame-Interpolation** + **pyJianYingDraft** | 8GB~16GB 显存 |",
        "| 我有 8GB~24GB 显卡，想本地免费生成视频片段 | **Wan2.2** / **HunyuanVideo-1.5** / **LTX-Video** | 8GB~24GB+ 显存 |",
        "",
        "## 📚 目录导航",
        "",
    ]

    if blueprints:
        lines.append(f"- [🧩 真实组合拳方案 / Workflow Blueprints ({len(blueprints)})](#workflow-blueprints)")
    for cat in categories:
        count = sum(1 for p in projects if p["category"] == cat["id"])
        lines.append(f"- [{cat['icon']} {cat['name_zh']} ({count})](#{cat['id']})")
    lines.extend([
        "- [🚀 一键启动食谱 (`recipes/`)](#-一键启动食谱-recipes)",
        "- [🛠️ 如何参与贡献](#️-如何参与贡献)",
        "",
    ])

    lines.extend(build_blueprints_zh(blueprints, project_map))

    for cat in categories:
        cat_projects = [p for p in projects if p["category"] == cat["id"]]
        lines.extend([
            f'<a id="{cat["id"]}"></a>',
            f"## {cat['icon']} {cat['name_zh']}",
            "",
            f"_{cat['desc_zh']}_",
            "",
            "| 项目 | 一句话简介 | 硬件门槛 | 输出形态 | 二次编辑支持 | 启动食谱 |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for p in cat_projects:
            sec_label = format_secondary_edit(p.get("secondary_edit"), "zh")
            recipe_cell = f"[🚀 食谱](./{p['recipe']})" if p.get("recipe") else "—"
            star_str = f" ⭐{format_stars(p.get('stars'))}" if p.get("stars") else ""
            lines.append(
                f"| [**{p['name']}**]({p['url']}){star_str} | {p['summary_zh']} | {p['hardware_zh']} | {p['output_zh']} | {sec_label} | {recipe_cell} |"
            )
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 🚀 一键启动食谱 (`recipes/`)",
        "",
        "针对高频项目，我们整理了经过验证的 Docker / 本地一键运行指南与常见避坑清单：",
        "",
        "- [MoneyPrinterTurbo 一键启动与避坑](./recipes/money-printer-turbo/README.md)",
        "- [Remotion 代码视频极速上手](./recipes/remotion-starter/README.md)",
        "- [VideoLingo 视频翻译配音快速部署](./recipes/videolingo-quick-start/README.md)",
        "- [VideoCaptioner（卡卡字幕助手）一键上手与避坑](./recipes/video-captioner/README.md)",
        "",
        "## 🛠️ 如何参与贡献",
        "",
        "本仓库由 `data/projects.json` 单一数据源驱动：",
        "",
        "1. Fork 本仓库并在 `data/projects.json` 中添加你推荐的开源 AI 视频项目或组合拳方案。",
        "2. 运行 `python3 scripts/build_readme.py` 自动同步中英文 README 与前端导航页数据。",
        "3. 提交 Pull Request！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。",
        "",
        "---",
        "",
        "如果这个项目帮你省下了踩坑时间，欢迎点一个 ⭐ **Star** 支持持续更新！",
        "",
    ])
    return "\n".join(lines)


def build_readme_en(data: dict) -> str:
    categories = data["categories"]
    projects = data["projects"]
    blueprints = data.get("blueprints", [])
    project_map = {p["id"]: p for p in projects}
    updated = data["meta"].get("updated_at", "")

    lines = [
        "# 🎬 AI Video Hub — Ready-to-Run Open-Source AI Video Toolkit",
        "",
        "> More than just another link dump. Curated by **real creation workflows** with a **hardware / cost / output comparison matrix**, **end-to-end workflow blueprints**, **ready-to-run recipes (`recipes/`)**, and an **interactive filterable web catalog**.",
        "",
        "**English** | [简体中文](./README.zh-CN.md) | [🌐 Interactive Web Catalog](https://fyzm-zhang.github.io/ai-video-hub/) | [🤝 Contributing](./CONTRIBUTING.md)",
        "",
        f"![Projects](https://img.shields.io/badge/Curated_Projects-{len(projects)}-blue?style=flat-square) "
        f"![Blueprints](https://img.shields.io/badge/Workflow_Blueprints-{len(blueprints)}-purple?style=flat-square) "
        f"![License](https://img.shields.io/badge/License-MIT-green?style=flat-square) "
        f"![Updated](https://img.shields.io/badge/Updated-{updated}-orange?style=flat-square)",
        "",
        "---",
        "",
        "## 🧭 Quick Picker",
        "",
        "| What do you want to build? | Top Picks | Hardware |",
        "| :--- | :--- | :--- |",
        "| One-click short videos from a topic (no GPU) | **MoneyPrinterTurbo** / **ShortGPT** / **OpenReels** | No GPU (API / CPU) |",
        "| High-quality video translation, subtitles & dubbing | **VideoLingo** / **pyVideoTrans** | CPU or 8GB VRAM |",
        "| Open-source voiceover & voice cloning (TTS) | **Fish Speech** / **CosyVoice** / **Kokoro-82M** | CPU or 6–8GB VRAM |",
        "| Let Claude Code / Cursor edit videos or CapCut drafts | **OpenMontage** / **mcp-video** / **cutcli-cookbook** | No GPU |",
        "| Code-driven product launch & motion graphics videos | **Remotion** / **Manim** | No GPU |",
        "| Post-gen polish: restore, relight, stitch & edit in CapCut | **CodeFormer** + **Light-A-Video** + **ComfyUI-Frame-Interpolation** + **pyJianYingDraft** | 8–16GB VRAM |",
        "| Self-hosted local video generation on your own GPU | **Wan2.2** / **HunyuanVideo-1.5** / **LTX-Video** | 8GB–24GB+ VRAM |",
        "",
        "## 📚 Categories",
        "",
    ]

    if blueprints:
        lines.append(f"- [🧩 Workflow Blueprints ({len(blueprints)})](#workflow-blueprints)")
    for cat in categories:
        count = sum(1 for p in projects if p["category"] == cat["id"])
        lines.append(f"- [{cat['icon']} {cat['name_en']} ({count})](#{cat['id']})")
    lines.extend([
        "- [🚀 Ready-to-Run Recipes (`recipes/`)](#-ready-to-run-recipes-recipes)",
        "- [🛠️ Contributing](#️-contributing)",
        "",
    ])

    lines.extend(build_blueprints_en(blueprints, project_map))

    for cat in categories:
        cat_projects = [p for p in projects if p["category"] == cat["id"]]
        lines.extend([
            f'<a id="{cat["id"]}"></a>',
            f"## {cat['icon']} {cat['name_en']}",
            "",
            f"_{cat['desc_en']}_",
            "",
            "| Project | Summary | Hardware | Output | Secondary Edit | Recipe |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for p in cat_projects:
            sec_label = format_secondary_edit(p.get("secondary_edit"), "en")
            recipe_cell = f"[🚀 Recipe](./{p['recipe']})" if p.get("recipe") else "—"
            star_str = f" ⭐{format_stars(p.get('stars'))}" if p.get("stars") else ""
            lines.append(
                f"| [**{p['name']}**]({p['url']}){star_str} | {p['summary_en']} | {p['hardware_en']} | {p['output_en']} | {sec_label} | {recipe_cell} |"
            )
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 🚀 Ready-to-Run Recipes (`recipes/`)",
        "",
        "Tested setup guides, Docker commands, and troubleshooting notes for popular tools:",
        "",
        "- [MoneyPrinterTurbo Quick Start](./recipes/money-printer-turbo/README.md)",
        "- [Remotion Starter Guide](./recipes/remotion-starter/README.md)",
        "- [VideoLingo Quick Deployment](./recipes/videolingo-quick-start/README.md)",
        "- [VideoCaptioner Quick Start & Tips](./recipes/video-captioner/README.md)",
        "",
        "## 🛠️ Contributing",
        "",
        "This repository is driven by a single source of truth (`data/projects.json`):",
        "",
        "1. Fork this repo and add your entry or workflow blueprint to `data/projects.json`.",
        "2. Run `python3 scripts/build_readme.py` to regenerate both READMEs and the web catalog data.",
        "3. Open a Pull Request! See [CONTRIBUTING.md](./CONTRIBUTING.md) for details.",
        "",
        "---",
        "",
        "If this hub saves you hours of setup and research, please consider giving it a ⭐ **Star**!",
        "",
    ])
    return "\n".join(lines)


def main():
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    README_EN.write_text(build_readme_en(data), encoding="utf-8")
    README_ZH.write_text(build_readme_zh(data), encoding="utf-8")

    DOCS_DATA_JS.parent.mkdir(parents=True, exist_ok=True)
    DOCS_DATA_JS.write_text(
        "// Auto-generated by scripts/build_readme.py — do not edit manually.\n"
        f"window.AI_VIDEO_HUB_DATA = {json.dumps(data, ensure_ascii=False, indent=2)};\n",
        encoding="utf-8",
    )
    print(
        f"✅ Generated {README_EN.name}, {README_ZH.name}, and docs/projects-data.js "
        f"({len(data['projects'])} projects, {len(data.get('blueprints', []))} blueprints)."
    )


if __name__ == "__main__":
    main()
