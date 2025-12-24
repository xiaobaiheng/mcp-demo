#!/bin/bash
# MCP HTTP 服务部署脚本
# 适用于 Ubuntu/Debian 系统

set -e

echo "================================================"
echo "🚀 MCP HTTP 服务部署脚本"
echo "================================================"
echo ""

# 1. 更新系统包
echo "📦 更新系统包..."
sudo apt-get update
sudo apt-get install -y python3 python3-pip git

# 2. 安装 Python 依赖
echo "📚 安装 Python 依赖..."
pip3 install mcp starlette uvicorn

# 3. 创建服务目录
echo "📁 创建服务目录..."
sudo mkdir -p /opt/mcp-service
sudo chown $USER:$USER /opt/mcp-service

# 4. 复制服务文件
echo "📄 复制服务文件..."
cp simple_mcp_http.py /opt/mcp-service/

# 5. 创建 systemd 服务
echo "⚙️  创建 systemd 服务..."
sudo tee /etc/systemd/system/mcp-http.service > /dev/null <<EOF
[Unit]
Description=MCP HTTP Service
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=/opt/mcp-service
ExecStart=/usr/bin/python3 /opt/mcp-service/simple_mcp_http.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# 6. 启动服务
echo "🔄 启动服务..."
sudo systemctl daemon-reload
sudo systemctl enable mcp-http.service
sudo systemctl start mcp-http.service

# 7. 配置防火墙
echo "🔥 配置防火墙..."
if command -v ufw &> /dev/null; then
    sudo ufw allow 8000/tcp
    echo "防火墙规则已添加"
fi

# 8. 显示服务状态
echo ""
echo "================================================"
echo "✅ 部署完成！"
echo "================================================"
echo ""
echo "📡 服务状态:"
sudo systemctl status mcp-http.service --no-pager

echo ""
echo "🌐 访问地址:"
echo "   http://$(curl -s ifconfig.me):8000/"
echo "   http://$(curl -s ifconfig.me):8000/sse"
echo ""
echo "📋 常用命令:"
echo "   启动服务: sudo systemctl start mcp-http"
echo "   停止服务: sudo systemctl stop mcp-http"
echo "   重启服务: sudo systemctl restart mcp-http"
echo "   查看日志: sudo journalctl -u mcp-http -f"
echo "   查看状态: sudo systemctl status mcp-http"
echo ""
