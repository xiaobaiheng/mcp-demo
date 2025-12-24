# MCP HTTP Service Dockerfile
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制服务文件
COPY simple_mcp_http.py .

# 暴露端口
EXPOSE 8000

# 启动服务
CMD ["python", "simple_mcp_http.py"]
