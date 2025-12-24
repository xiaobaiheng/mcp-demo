"""
MCP Server with stdio and SSE Transport Support
支持 stdio 和 SSE 两种传输方式的 MCP 服务器

SSE 长连接实现原理：
- HTTP 响应头：Content-Type: text/event-stream
- 连接保持打开，服务器可以持续推送数据
- 非 URL 后缀识别，而是通过响应头识别

长连接的意义：
- 实时通信：无需轮询，立即收到响应
- 双向通信：支持 MCP JSON-RPC 协议完整功能
- 远程访问：通过 HTTP 暴露服务，可远程连接
- Inspector 支持：保持 MCP 协议，可用 Inspector 测试
"""

import asyncio
import click
from datetime import datetime
from mcp.server import Server
from mcp import types
from mcp.server.stdio import stdio_server


# 创建 MCP 服务器实例
app = Server("MCP Demo")


# ===== 工具装饰器 =====

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    """列出所有可用工具"""
    return [
        types.Tool(
            name="add",
            description="计算两个整数的和",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "integer", "description": "第一个整数"},
                    "b": {"type": "integer", "description": "第二个整数"},
                },
                "required": ["a", "b"],
            },
        ),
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
            name="get_current_time",
            description="获取当前服务器时间 (YYYY-MM-DD HH:MM:SS)",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
    ]


@app.call_tool()
async def call_tool(
    name: str, arguments: dict
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """处理工具调用"""
    if name == "add":
        a = arguments.get("a", 0)
        b = arguments.get("b", 0)
        result = a + b
        return [types.TextContent(type="text", text=str(result))]
    
    elif name == "reverse_string":
        text = arguments.get("text", "")
        result = text[::-1]
        return [types.TextContent(type="text", text=result)]
    
    elif name == "get_current_time":
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return [types.TextContent(type="text", text=current_time)]
    
    else:
        raise ValueError(f"Unknown tool: {name}")


# ===== 资源装饰器 =====

@app.list_resources()
async def list_resources() -> list[types.Resource]:
    """列出所有可用资源"""
    return [
        types.Resource(
            uri="greeting://example",
            name="Greeting Example",
            description="获取个性化问候语。使用格式: greeting://{name}",
            mimeType="text/plain",
        )
    ]


@app.read_resource()
async def read_resource(uri: str) -> str:
    """读取资源内容"""
    if uri.startswith("greeting://"):
        name = uri.replace("greeting://", "")
        if not name:
            name = "World"
        return f"Hello, {name}! Welcome to the MCP Demo Server."
    else:
        raise ValueError(f"Unknown resource: {uri}")


# ===== 提示词装饰器 =====

@app.list_prompts()
async def list_prompts() -> list[types.Prompt]:
    """列出所有可用提示词"""
    return [
        types.Prompt(
            name="code_review",
            description="生成代码审查提示词",
            arguments=[
                types.PromptArgument(
                    name="code",
                    description="需要审查的代码",
                    required=True,
                )
            ],
        )
    ]


@app.get_prompt()
async def get_prompt(name: str, arguments: dict | None = None) -> types.GetPromptResult:
    """获取提示词内容"""
    if name == "code_review":
        code = arguments.get("code", "") if arguments else ""
        prompt_text = f"""Please review the following code and provide feedback on:
1. Code quality and best practices
2. Potential bugs or issues
3. Performance considerations
4. Suggestions for improvement

Code to review:
```
{code}
```

Please provide a detailed review."""
        
        return types.GetPromptResult(
            description="代码审查提示词",
            messages=[
                types.PromptMessage(
                    role="user",
                    content=types.TextContent(type="text", text=prompt_text),
                )
            ],
        )
    else:
        raise ValueError(f"Unknown prompt: {name}")


# ===== 主函数和传输层 =====

@click.command()
@click.option(
    "--transport",
    type=click.Choice(["stdio", "sse"]),
    default="stdio",
    help="传输类型：stdio 或 sse",
)
@click.option(
    "--port",
    type=int,
    default=3001,
    help="SSE 模式的端口号（仅在 transport=sse 时有效）",
)
def main(port: int, transport: str) -> int:
    """
    MCP Demo Server - 支持 stdio 和 SSE 两种传输方式
    
    使用方式：
    - stdio 模式（本地开发）：
      python sse_server.py --transport stdio
      或使用 Inspector：
      npx @modelcontextprotocol/inspector uv run python sse_server.py --transport stdio
    
    - SSE 模式（远程访问）：
      python sse_server.py --transport sse --port 3001
      然后使用 Inspector 连接：
      npx @modelcontextprotocol/inspector http://localhost:3001/sse
    """
    
    if transport == "stdio":
        print("🚀 启动 MCP Server (stdio 模式)...", flush=True)
        print("📖 使用 Inspector 测试: npx @modelcontextprotocol/inspector uv run python sse_server.py --transport stdio", flush=True)
        print("", flush=True)
        
        # 使用 stdio 传输
        async def run_stdio():
            async with stdio_server() as (read_stream, write_stream):
                await app.run(
                    read_stream,
                    write_stream,
                    app.create_initialization_options()
                )
        
        asyncio.run(run_stdio())
        
    elif transport == "sse":
        print(f"🚀 启动 MCP Server (SSE 模式) on port {port}...", flush=True)
        print(f"📡 SSE Endpoint: http://localhost:{port}/sse", flush=True)
        print(f"🔍 使用 Inspector 测试: npx @modelcontextprotocol/inspector http://localhost:{port}/sse", flush=True)
        print("", flush=True)
        print("💡 SSE 长连接说明：", flush=True)
        print("   - HTTP 响应头：Content-Type: text/event-stream", flush=True)
        print("   - 连接保持打开，服务器可持续推送数据", flush=True)
        print("   - 支持 MCP JSON-RPC 协议，可用 Inspector 测试", flush=True)
        print("", flush=True)
        
        # 导入 SSE 相关模块
        from mcp.server.sse import SseServerTransport
        from starlette.applications import Starlette
        from starlette.routing import Route, Mount
        from starlette.responses import Response
        from starlette.middleware.cors import CORSMiddleware
        import uvicorn

        # 创建 SSE 传输实例
        sse = SseServerTransport("/messages/")

        # 创建 SSE 传输处理函数
        async def handle_sse(request):
            async with sse.connect_sse(
                request.scope, request.receive, request._send
            ) as streams:
                await app.run(
                    streams[0], streams[1], app.create_initialization_options()
                )
            # 必须返回 Response 避免 TypeError
            return Response()

        # 创建 Starlette 应用
        starlette_app = Starlette(
            routes=[
                Route("/sse", endpoint=handle_sse, methods=["GET"]),
                Mount("/messages/", app=sse.handle_post_message),
            ],
        )
        
        # 添加 CORS 中间件支持跨域访问
        starlette_app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],  # 允许所有来源，生产环境应限制具体域名
            allow_credentials=True,
            allow_methods=["*"],  # 允许所有方法
            allow_headers=["*"],  # 允许所有请求头
        )

        # 启动 uvicorn 服务器
        uvicorn.run(
            starlette_app,
            host="0.0.0.0",
            port=port,
            log_level="info"
        )
    
    return 0


if __name__ == "__main__":
    main()
