# 🚀 MoneyPrinterTurbo 一键启动与避坑指南

> 原始项目：[harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)  
> 适用场景：无独立显卡，输入一个主题即可全自动生成文案、素材、配音与字幕的横/竖屏短视频。

## 1. Docker 一键启动（最推荐，免配 Python/FFmpeg 环境）

```bash
git clone https://github.com/harry0703/MoneyPrinterTurbo.git
cd MoneyPrinterTurbo
cp config.example.toml config.toml
docker compose up -d
```

启动后在浏览器打开 `http://localhost:8501` 即可进入 Web 界面。

## 2. 最小必填配置 (`config.toml`)

1. **LLM API**：支持 DeepSeek、Qwen、Moonshot、OpenAI、Gemini 或本地 Ollama，任选其一填好 `api_key`。
2. **素材库 API**：前往 [Pexels](https://www.pexels.com/api/) 或 Pixabay 免费申请一个 API Key 填入 `pexels_api_keys`。
3. **配音（TTS）**：默认内置微软 Edge-TTS，**完全免费且中文效果自然**，无需额外配置即可使用。

## 3. 常见避坑

- **国内网络拉取素材慢 / 超时**：在 `config.toml` 中配置 `proxy` 或在系统环境开启代理。
- **字幕乱码或字体缺失**：确保 `resource/fonts/` 目录下存在中文字体（项目自带思源黑体等，Web 界面中选择中文字体即可）。
- **想提升画面相关性**：尽量把自动生成的英文检索词手动精简为 2~3 个具体名词，素材匹配度会明显提高。
