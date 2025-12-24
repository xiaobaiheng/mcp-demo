#!/usr/bin/env python3
"""
简单的 MCP HTTP 服务 Demo
这是一个可以通过 HTTP 访问的 MCP 服务示例

功能：
- 提供基础计算工具（加法、乘法）
- 提供字符串处理工具（反转、转大写）
- 提供实用工具（获取当前时间、生成随机数）

使用方式：
1. 安装依赖：pip install mcp starlette uvicorn
2. 启动服务：python simple_mcp_http.py
3. 访问地址：http://localhost:8000/sse
4. 使用 MCP Inspector 测试：npx @modelcontextprotocol/inspector http://localhost:8000/sse
"""

import asyncio
import random
from datetime import datetime
from mcp.server import Server
from mcp import types
from mcp.server.sse import SseServerTransport
from starlette.applications import Starlette
from starlette.routing import Route, Mount
from starlette.responses import Response, JSONResponse
from starlette.middleware.cors import CORSMiddleware
import uvicorn

# 创建 MCP 服务器实例
app = Server("Simple MCP HTTP Demo")

print("=" * 60)
print("🚀 Simple MCP HTTP Service Demo")
print("=" * 60)
print()

# ==================== 工具定义 ====================

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    """列出所有可用工具"""
    return [
        # 数学计算工具
        types.Tool(
            name="add",
            description="计算两个数字的和",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "第一个数字"},
                    "b": {"type": "number", "description": "第二个数字"},
                },
                "required": ["a", "b"],
            },
        ),
        types.Tool(
            name="multiply",
            description="计算两个数字的乘积",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "第一个数字"},
                    "b": {"type": "number", "description": "第二个数字"},
                },
                "required": ["a", "b"],
            },
        ),
        
        # 字符串处理工具
        types.Tool(
            name="reverse_string",
            description="反转字符串",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "需要反转的字符串"},
                },
                "required": ["text"],
            },
        ),
        types.Tool(
            name="to_uppercase",
            description="将字符串转换为大写",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "需要转换的字符串"},
                },
                "required": ["text"],
            },
        ),
        
        # 实用工具
        types.Tool(
            name="get_time",
            description="获取当前服务器时间",
            inputSchema={
                "type": "object",
                "properties": {
                    "format": {
                        "type": "string",
                        "description": "时间格式 (默认: YYYY-MM-DD HH:MM:SS)",
                        "enum": ["datetime", "date", "time", "timestamp"]
                    },
                },
            },
        ),
        types.Tool(
            name="random_number",
            description="生成指定范围内的随机整数",
            inputSchema={
                "type": "object",
                "properties": {
                    "min": {"type": "integer", "description": "最小值 (默认: 1)"},
                    "max": {"type": "integer", "description": "最大值 (默认: 100)"},
                },
            },
        ),
    ]

@app.call_tool()
async def call_tool(
    name: str, arguments: dict
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """处理工具调用"""
    
    # 数学计算工具
    if name == "add":
        a = arguments.get("a", 0)
        b = arguments.get("b", 0)
        result = a + b
        return [types.TextContent(
            type="text",
            text=f"计算结果: {a} + {b} = {result}"
        )]
    
    elif name == "multiply":
        a = arguments.get("a", 0)
        b = arguments.get("b", 0)
        result = a * b
        return [types.TextContent(
            type="text",
            text=f"计算结果: {a} × {b} = {result}"
        )]
    
    # 字符串处理工具
    elif name == "reverse_string":
        text = arguments.get("text", "")
        result = text[::-1]
        return [types.TextContent(
            type="text",
            text=f"原始字符串: {text}\n反转后: {result}"
        )]
    
    elif name == "to_uppercase":
        text = arguments.get("text", "")
        result = text.upper()
        return [types.TextContent(
            type="text",
            text=f"原始字符串: {text}\n转大写后: {result}"
        )]
    
    # 实用工具
    elif name == "get_time":
        format_type = arguments.get("format", "datetime")
        now = datetime.now()
        
        if format_type == "date":
            result = now.strftime("%Y-%m-%d")
        elif format_type == "time":
            result = now.strftime("%H:%M:%S")
        elif format_type == "timestamp":
            result = str(int(now.timestamp()))
        else:  # datetime
            result = now.strftime("%Y-%m-%d %H:%M:%S")
        
        return [types.TextContent(
            type="text",
            text=f"当前时间: {result}"
        )]
    
    elif name == "random_number":
        min_val = arguments.get("min", 1)
        max_val = arguments.get("max", 100)
        result = random.randint(min_val, max_val)
        return [types.TextContent(
            type="text",
            text=f"随机数 (范围 {min_val}-{max_val}): {result}"
        )]
    
    else:
        raise ValueError(f"未知工具: {name}")

# ==================== 资源定义 ====================

@app.list_resources()
async def list_resources() -> list[types.Resource]:
    """列出所有可用资源"""
    return [
        types.Resource(
            uri="demo://info",
            name="服务信息",
            description="获取 MCP 服务的基本信息",
            mimeType="text/plain",
        ),
        types.Resource(
            uri="demo://status",
            name="服务状态",
            description="获取当前服务运行状态",
            mimeType="application/json",
        ),
    ]

@app.read_resource()
async def read_resource(uri: str) -> str:
    """读取资源内容"""
    if uri == "demo://info":
        return """
Simple MCP HTTP Service Demo
=============================

这是一个简单的 MCP HTTP 服务示例。

可用工具：
- add: 计算两个数字的和
- multiply: 计算两个数字的乘积
- reverse_string: 反转字符串
- to_uppercase: 将字符串转换为大写
- get_time: 获取当前时间
- random_number: 生成随机数

访问地址: http://localhost:8000/sse
使用 Inspector 测试: npx @modelcontextprotocol/inspector http://localhost:8000/sse
"""
    
    elif uri == "demo://status":
        status_info = {
            "service": "Simple MCP HTTP Demo",
            "status": "running",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "endpoint": "http://localhost:8000/sse"
        }
        import json
        return json.dumps(status_info, indent=2, ensure_ascii=False)
    
    else:
        raise ValueError(f"未知资源: {uri}")

# ==================== HTTP 服务器设置 ====================

# 创建 SSE 传输实例
sse = SseServerTransport("/messages/")

async def handle_sse(request):
    """处理 SSE 连接"""
    async with sse.connect_sse(
        request.scope, request.receive, request._send
    ) as streams:
        await app.run(
            streams[0], streams[1], app.create_initialization_options()
        )
    return Response()

async def handle_health(request):
    """健康检查接口"""
    return JSONResponse({
        "status": "healthy",
        "service": "Simple MCP HTTP Demo",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

async def handle_root(request):
    """根路径返回服务信息"""
    html = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Simple MCP HTTP Demo</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        h1 {
            color: #667eea;
            text-align: center;
            margin-bottom: 30px;
        }
        .status {
            background: #e8f5e9;
            border-left: 4px solid #4caf50;
            padding: 15px;
            margin: 20px 0;
        }
        .endpoint {
            background: #f5f5f5;
            padding: 15px;
            border-radius: 5px;
            font-family: monospace;
            margin: 20px 0;
        }
        .tools {
            margin: 20px 0;
        }
        .tool-item {
            background: #f9f9f9;
            padding: 10px;
            margin: 10px 0;
            border-radius: 5px;
            border-left: 3px solid #667eea;
        }
        .command {
            background: #263238;
            color: #aed581;
            padding: 15px;
            border-radius: 5px;
            font-family: monospace;
            margin: 20px 0;
            overflow-x: auto;
        }
        a {
            color: #667eea;
            text-decoration: none;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Simple MCP HTTP Demo</h1>
        
        <div class="status">
            <strong>✅ 服务运行中</strong><br>
            当前时间: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """
        </div>
        
        <h2>📡 MCP 端点</h2>
        <div class="endpoint">
            <strong>SSE Endpoint:</strong> <a href="/sse" target="_blank">http://localhost:8000/sse</a>
        </div>
        
        <h2>🔧 可用工具</h2>
        <div class="tools">
            <div class="tool-item"><strong>add</strong> - 计算两个数字的和</div>
            <div class="tool-item"><strong>multiply</strong> - 计算两个数字的乘积</div>
            <div class="tool-item"><strong>reverse_string</strong> - 反转字符串</div>
            <div class="tool-item"><strong>to_uppercase</strong> - 将字符串转换为大写</div>
            <div class="tool-item"><strong>get_time</strong> - 获取当前时间</div>
            <div class="tool-item"><strong>random_number</strong> - 生成随机数</div>
        </div>
        
        <h2>🧪 使用 MCP Inspector 测试</h2>
        <div class="command">
            npx @modelcontextprotocol/inspector http://localhost:8000/sse
        </div>
        
        <h2>🔗 其他接口</h2>
        <ul>
            <li><a href="/health">/health</a> - 健康检查</li>
            <li><a href="/sse">/sse</a> - MCP SSE 端点</li>
        </ul>
    </div>
</body>
</html>
"""
    return Response(content=html, media_type="text/html")

# 创建 Starlette 应用
starlette_app = Starlette(
    routes=[
        Route("/", endpoint=handle_root, methods=["GET"]),
        Route("/health", endpoint=handle_health, methods=["GET"]),
        Route("/sse", endpoint=handle_sse, methods=["GET"]),
        Mount("/messages/", app=sse.handle_post_message),
    ],
)

# 添加 CORS 中间件支持跨域访问
starlette_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== 主函数 ====================

def main():
    """启动 HTTP 服务"""
    PORT = 8000
    
    print(f"📡 MCP SSE Endpoint: http://localhost:{PORT}/sse")
    print(f"🏠 Web Interface: http://localhost:{PORT}/")
    print(f"❤️  Health Check: http://localhost:{PORT}/health")
    print()
    print("🧪 使用 MCP Inspector 测试:")
    print(f"   npx @modelcontextprotocol/inspector http://localhost:{PORT}/sse")
    print()
    print("=" * 60)
    print()
    
    # 启动 uvicorn 服务器
    uvicorn.run(
        starlette_app,
        host="0.0.0.0",
        port=PORT,
        log_level="info"
    )

if __name__ == "__main__":
    main()
