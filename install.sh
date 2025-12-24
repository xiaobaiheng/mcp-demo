#!/bin/bash

# Todo Manager MCP 安装脚本 (macOS/Linux)

echo "================================"
echo "Todo Manager MCP 安装程序"
echo "================================"
echo ""

# 检查 Python 版本
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python 3"
    echo "请先安装 Python 3.10 或更高版本"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✓ 检测到 Python $PYTHON_VERSION"

# 检查 Python 版本是否满足要求 (>= 3.10)
PYTHON_MAJOR=$(python3 -c 'import sys; print(sys.version_info[0])')
PYTHON_MINOR=$(python3 -c 'import sys; print(sys.version_info[1])')

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]); then
    echo "❌ 错误: Python 版本过低"
    echo "需要 Python 3.10 或更高版本，当前版本: $PYTHON_VERSION"
    exit 1
fi

# 获取脚本所在目录（项目根目录）
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
echo "✓ 项目目录: $SCRIPT_DIR"
echo ""

# 安装依赖
echo "正在安装依赖..."
if command -v uv &> /dev/null; then
    echo "使用 uv 安装..."
    uv sync
else
    echo "使用 pip 安装..."
    pip3 install mcp
fi

if [ $? -ne 0 ]; then
    echo "❌ 依赖安装失败"
    exit 1
fi

echo "✓ 依赖安装成功"
echo ""

# 检测 Claude Desktop 配置文件位置
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    CONFIG_DIR="$HOME/Library/Application Support/Claude"
else
    # Linux
    CONFIG_DIR="$HOME/.config/Claude"
fi

CONFIG_FILE="$CONFIG_DIR/claude_desktop_config.json"

echo "================================"
echo "配置 Claude Desktop"
echo "================================"
echo ""
echo "配置文件位置: $CONFIG_FILE"
echo ""

# 创建配置目录（如果不存在）
mkdir -p "$CONFIG_DIR"

# 生成配置
MAIN_PY_PATH="$SCRIPT_DIR/main.py"
NEW_CONFIG=$(cat <<EOF
{
  "mcpServers": {
    "todo-manager": {
      "command": "python3",
      "args": ["$MAIN_PY_PATH"]
    }
  }
}
EOF
)

# 检查配置文件是否存在
if [ -f "$CONFIG_FILE" ]; then
    echo "检测到现有配置文件"
    echo ""
    echo "请选择操作："
    echo "1) 自动合并配置（推荐）"
    echo "2) 备份并替换配置"
    echo "3) 手动配置（显示配置内容后退出）"
    echo ""
    read -p "请输入选项 (1/2/3): " choice
    
    case $choice in
        1)
            echo ""
            echo "正在合并配置..."
            # 使用 Python 合并 JSON
            python3 - <<PYTHON_SCRIPT
import json
import sys

try:
    with open('$CONFIG_FILE', 'r') as f:
        config = json.load(f)
    
    if 'mcpServers' not in config:
        config['mcpServers'] = {}
    
    config['mcpServers']['todo-manager'] = {
        'command': 'python3',
        'args': ['$MAIN_PY_PATH']
    }
    
    with open('$CONFIG_FILE', 'w') as f:
        json.dump(config, f, indent=2)
    
    print('✓ 配置合并成功')
    sys.exit(0)
except Exception as e:
    print(f'❌ 配置合并失败: {e}')
    sys.exit(1)
PYTHON_SCRIPT
            ;;
        2)
            echo ""
            echo "正在备份原配置..."
            BACKUP_FILE="${CONFIG_FILE}.backup.$(date +%Y%m%d_%H%M%S)"
            cp "$CONFIG_FILE" "$BACKUP_FILE"
            echo "✓ 备份已保存到: $BACKUP_FILE"
            echo ""
            echo "正在写入新配置..."
            echo "$NEW_CONFIG" > "$CONFIG_FILE"
            echo "✓ 配置已更新"
            ;;
        3)
            echo ""
            echo "请手动添加以下配置到 $CONFIG_FILE："
            echo ""
            echo "$NEW_CONFIG"
            echo ""
            exit 0
            ;;
        *)
            echo "无效选项"
            exit 1
            ;;
    esac
else
    echo "创建新配置文件..."
    echo "$NEW_CONFIG" > "$CONFIG_FILE"
    echo "✓ 配置文件已创建"
fi

echo ""
echo "================================"
echo "安装完成！"
echo "================================"
echo ""
echo "下一步："
echo "1. 重启 Claude Desktop"
echo "2. 在 Claude 中尝试说：'帮我添加一个待办事项：测试 MCP'"
echo "3. 待办事项将保存在: ~/.mcp_todos.html"
echo ""
echo "提示: 你可以直接用浏览器打开 ~/.mcp_todos.html 查看待办列表"
echo ""
