# 贡献指南 / Contributing to AI Video Hub

欢迎推荐高质量、真正好用的开源 AI 视频项目，或补充一键启动食谱（`recipes/`）！

## 收录标准

1. **开源可复现**：必须是公开可访问的开源仓库（不收录纯闭源商业软文）。
2. **近期可用**：优先收录仍在维护、文档清晰、能实际跑通的项目。
3. **信息真实完整**：请如实填写硬件门槛（无卡 / 8GB / 24GB+）和中文支持度。

## 如何提交一个新项目

1. Fork 本仓库并克隆到本地。
2. 编辑 [`data/projects.json`](./data/projects.json)，在 `projects` 数组中添加一条记录：

```json
{
  "id": "your-project-id",
  "name": "ProjectName",
  "repo": "owner/repo",
  "url": "https://github.com/owner/repo",
  "category": "short-video-automation",
  "summary_zh": "一句话中文简介",
  "summary_en": "One-sentence English summary",
  "hardware_zh": "无卡可用（纯 API / CPU）",
  "hardware_en": "No GPU required (API / CPU)",
  "gpu_tier": "no-gpu",
  "cost_zh": "开源免费",
  "cost_en": "Free",
  "zh_support": "excellent",
  "output_zh": "MP4 成片",
  "output_en": "MP4 Video",
  "tags": ["no-gpu", "zh-friendly"],
  "recipe": null,
  "stars": null,
  "last_pushed": null
}
```

3. 运行生成脚本，自动更新中英文 README 和网页数据：

```bash
python3 scripts/build_readme.py
```

4. 提交 Pull Request，并在描述中简单说明该项目的适用场景或实测体验！
