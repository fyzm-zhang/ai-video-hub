# 🚀 VideoCaptioner（卡卡字幕助手）一键上手与避坑指南

> 原始项目：[WEIFENG2333/VideoCaptioner](https://github.com/WEIFENG2333/VideoCaptioner)  
> 适用场景：无独立显卡可用，全自动完成语音识别、LLM 语义断句纠错、多语种翻译与高颜值字幕压制，非常适合口播与海外视频搬运。

## 1. 最省心安装方式（免配环境）

前往官方 [Releases 页面](https://github.com/WEIFENG2333/VideoCaptioner/releases) 直接下载对应系统的打包安装包（Windows / macOS），解压或安装即可打开桌面界面。

如果想从源码运行（Python 3.10+）：

```bash
git clone https://github.com/WEIFENG2333/VideoCaptioner.git
cd VideoCaptioner
pip install -r requirements.txt
python main.py
```

## 2. 推荐零成本 / 低成本配置组合

1. **语音识别（ASR）**：无显卡可直接选内置的免费在线接口或本地 `Faster-Whisper`（CPU 模式也能跑）；有 4GB+ 显存直接开 GPU 加速，速度提升 5~10 倍。
2. **断句与翻译（LLM）**：填入 DeepSeek、Qwen、OpenAI 或本地 Ollama 的 API Key，开启「LLM 语义断句 + 错别字校正」，中文字幕可读性会比纯 Whisper 提升一个档次。
3. **二次编辑衔接**：如果还想进剪映或 Premiere 微调样式，导出时保留 `.srt` 或 `.ass` 字幕轨，直接拖进剪映即可继续编辑，不必强行硬压制。

## 3. 常见避坑

- **macOS 提示“无法打开，因为无法验证开发者”**：在终端执行 `xattr -cr /Applications/VideoCaptioner.app` 后再打开。
- **压制硬字幕时中文变成方框**：在样式设置中手动选择本机已安装的中文字体（如思源黑体 / 苹方 / 微软雅黑）。
- **长视频翻译断句不齐**：在「专业术语表」里提前填入人名、产品名和缩写，可大幅减少大模型翻车。
