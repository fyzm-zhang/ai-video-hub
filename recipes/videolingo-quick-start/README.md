# 🚀 VideoLingo 视频翻译与配音快速部署

> 原始项目：[Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo)  
> 适用场景：将海外 YouTube / 播客 / 课程视频高质量翻译为中文字幕，并可选生成克隆音色配音。

## 1. 本地一键安装

建议先准备 Conda（Python 3.10）和 FFmpeg：

```bash
git clone https://github.com/Huanshere/VideoLingo.git
cd VideoLingo
conda create -n videolingo python=3.10.0 -y
conda activate videolingo
python install.py
```

安装完成后启动 Web 界面：

```bash
streamlit run st.py
```

## 2. 常见避坑

- **没有 NVIDIA 显卡能跑吗？**：可以，安装脚本支持 CPU 模式（或 Apple Silicon MPS），只是 Whisper 语音识别和人声分离速度会比 GPU 慢一些。
- **翻译质量调优**：在侧边栏优先选择指令遵循能力强的大模型（如 Claude、GPT-4o、DeepSeek 等），并在自定义术语表中提前填入专有名词。
- **HuggingFace 模型下载慢**：国内网络可在运行前设置环境变量 `export HF_ENDPOINT=https://hf-mirror.com`。
