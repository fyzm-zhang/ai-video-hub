# 🚀 Remotion 代码视频极速上手

> 原始项目：[remotion-dev/remotion](https://github.com/remotion-dev/remotion)  
> 适用场景：用 React / HTML / CSS 写代码生成帧级精准动效视频（产品发布片、数据可视化、口播动效卡片），非常适合搭配 AI 编程助手（Cursor / Claude Code / Antigravity）生成代码。

## 1. 一分钟初始化新项目

确保本机已安装 Node.js 18+：

```bash
npx create-video@latest my-ai-video
cd my-ai-video
npm run dev
```

浏览器会自动打开 Remotion Studio，支持实时拖拽时间线预览每一帧。

## 2. 渲染导出 MP4

```bash
npx remotion render src/index.ts MyComp out/video.mp4
```

## 3. 搭配 AI 写视频的实用技巧

- **清晰指定画幅与帧率**：在给 AI 的 Prompt 中明确写出 `1920x1080`（横屏）或 `1080x1920`（竖屏）、`30fps` 以及总时长。
- **善用 `spring()` 与 `interpolate()`**：让文字弹入、卡片缩放有自然缓动，避免生硬的线性位移。
- **中文排版**：直接在 CSS 中引入 Google Fonts（如 `Noto Sans SC`）或本地字体文件，渲染前确保字体加载完成。
