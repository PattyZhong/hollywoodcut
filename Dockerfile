FROM python:3.10-slim

WORKDIR /app

# 安装必要的系统依赖 (针对 Streamlit 或图像处理)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖配置并安装
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 复制应用程序代码
COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
