#🎬 AI 瞬间探班 (Instant MovieSet)

这是一个基于 [Streamlit](https://streamlit.io/) 和 Google Gemini大模型打造的创意 Web 应用程序：只需上传一张个人的正面自拍并输入一部电影的名称，AI 会自动为你生成一张属于你本人的“剧组现场探班照/花絮合影”。

## 🌟 核心功能

1. **自动提取相貌特征**：上传个人照，AI 通过视觉模型反推并详细提取您的面部长相特征。
2. **场景联想与扩写**：根据指令及参考电影名称（例如：《星际穿越》、《黑客帝国》），通过自然语言生成 150 字以内的精细英文生图提示词。
3. **真实片场还原**：使用提示词向图像成型接口传递信息，从而快速获得像模像样的 "侧拍" 片场剧组合集并可提供下载。

## ⚠️ 安全与隐私说明

- **密钥隔离保护**：项目代码中未硬编码暴露任何敏感信息。您的 **Gemini API Key** 必须自行申请，仅在运行期间于浏览器端或通过环境变量输入，**不会上传到 Github 或服务器日志**中。
- **请勿推送 `.env` 文件**：如果您在本地进行调试使用，请只将参数填入 `.env` 文件，该文件已被 `.gitignore` 保护。

## 🚀 本地运行指南

1. **配置环境参数（可选）**
   您可以参考 `.env.example`，在项目根目录自己新建一个 `.env` 文件用来管理本地参数：
   ```bash
   cp .env.example .env
   # 在新创建的.env中写入你本地的 GEMINI_API_KEY，注意千万不要将它推送！
   ```

2. **安装依赖依赖**
   请确保您已经安装了 Python >= 3.10。
   ```bash
   # 为防止冲突建议使用虚拟环境
   python -m venv venv
   source venv/bin/activate  # （Windows环境则用：.\venv\Scripts\activate）

   pip install -r requirements.txt
   ```

3. **启动应用程序**
   ```bash
   python -m streamlit run app.py
   ```
   之后会自动在浏览器弹出 `http://localhost:8501`。如果界面上出现要求配置左侧栏 API 键，请手动输入您的 Gemini API key 以进行使用。

## 📦 部署工作流说明 (Docker & Github Actions)

本项目采用了基于 Docker 的跨平台自动化交付方案。

1. 当您将代码 `push` 到 Github 的 `main` 仓库主分支后，将会自动触发根目录下 `.github/workflows/deploy.yml` 里面定义的 Github Action 工作流。
2. 工作流将自动通过 `Dockerfile` 为您构建应用程序的镜像包，并推送托管至 **GitHub Container Registry (GHCR)**。
3. 您可以在任何安装了 Docker 的云服务器（比如阿里云、AWS 等）或个人设备上轻松部署：
   ```bash
   docker pull ghcr.io/<你的github用户名>/hollywoodcut:main
   docker run -p 8501:8501 ghcr.io/<你的github用户名>/hollywoodcut:main
   ```
   *注意替换名为 `<你的github用户名>`。若您的 Registry 设置为私有，则需用具有权限的 token 登录 `docker login ghcr.io`.*
