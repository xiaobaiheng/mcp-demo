### SSE MCP Server 实现计划 ###
基于用户提供的代码示例，创建一个支持 stdio 和 SSE 双模式的 MCP Server，端口 3001，包含 main.py 中的所有工具、资源和提示词

# SSE MCP Server 实现计划

## 1. 依赖配置

### 1.1 更新 pyproject.toml
- 添加 `click>=8.0.0` 依赖（用于命令行参数）
- 确保已有 starlette 依赖
- 运行 `uv sync` 安装依赖

## 2. 创建 sse_server.py

### 2.1 导入模块
- 从 `mcp.server` 导入 `Server` 类（注意：不是 FastMCP）
- 导入 `click` 用于命令行参数
- 导入 `asyncio` 处理异步
- 导入 `datetime` 用于工具实现
- 导入 MCP types：`Tool`, `TextContent`, `Resource`, `Prompt`

### 2.2 命令行参数配置
使用 click 定义两个参数：
- `--port`：端口号，默认 3001
- `--transport`：传输类型，可选 "stdio" 或 "sse"，默认 "sse"

### 2.3 创建 Server 实例
```
app = Server("MCP Demo")
```

### 2.4 实现工具装饰器

#### @app.list_tools()
返回工具列表，包含：
- add：计算两个整数的和
- reverse_string：反转字符串
- get_current_time：获取当前时间

#### @app.call_tool()
处理工具调用逻辑：
- 根据 name 参数判断调用哪个工具
- 从 arguments 获取参数
- 执行对应的业务逻辑
- 返回 TextContent 结果

### 2.5 实现资源装饰器

#### @app.list_resources()
返回资源列表：
- greeting 资源，URI 格式：`greeting://{name}`

#### @app.read_resource()
处理资源读取：
- 解析 URI 获取 name 参数
- 返回个性化问候语

### 2.6 实现提示词装饰器

#### @app.list_prompts()
返回提示词列表：
- code_review：代码审查提示词模板

#### @app.get_prompt()
处理提示词获取：
- 根据 name 和 arguments 生成提示词内容

### 2.7 传输层实现

#### stdio 模式
- 从 `mcp.server.stdio` 导入 `stdio_server`
- 使用 `stdio_server()` 包装 app
- 异步运行服务器

#### SSE 模式
- 从 `mcp.server.sse` 导入 `SseServerTransport`
- 从 `starlette.applications` 导入 `Starlette`
- 从 `starlette.routing` 导入 `Route`
- 创建 SSE 传输实例
- 配置 Starlette 应用，路由到 `/sse` 端点
- 使用 `uvicorn.run()` 启动服务器

### 2.8 main 函数
- 使用 click 装饰器
- 根据 transport 参数选择对应的传输方式
- 提供清晰的启动信息输出

## 3. 清理工作

### 3.1 删除文件
- 删除 `http_server.py`（REST API 版本，不再需要）
- 保留 `main.py`（FastMCP 版本，作为参考）

### 3.2 更新 sse_server.py（如已存在）
- 完全重写为符合图片中代码结构的版本

## 4. 测试验证

### 4.1 stdio 模式测试
```bash
# 启动 stdio 模式
uv run python sse_server.py --transport stdio

# 使用 Inspector 测试
npx @modelcontextprotocol/inspector uv run python sse_server.py --transport stdio
```

### 4.2 SSE 模式测试
```bash
# 启动 SSE 模式（终端 1）
uv run python sse_server.py --transport sse --port 3001

# 使用 Inspector 测试（终端 2）
npx @modelcontextprotocol/inspector http://localhost:3001/sse
```

## 5. SSE 长连接说明文档

在代码注释或启动信息中说明：

### 5.1 SSE 长连接实现原理
- HTTP 响应头：`Content-Type: text/event-stream`
- 连接保持打开，服务器持续推送
- 非 URL 后缀识别，而是响应头识别

### 5.2 长连接的意义
- 实时通信：无需轮询
- 双向通信：支持 MCP 协议完整功能
- 远程访问：通过 HTTP 暴露服务
- Inspector 支持：保持 MCP JSON-RPC 协议

## 6. 预期结果

完成后项目结构：
```
mcp-demo/
├── main.py           # FastMCP 版本（保留作为参考）
├── sse_server.py     # 新的 SSE/stdio 双模式服务器
├── pyproject.toml    # 更新后的依赖配置
└── README.md
```

使用方式：
- stdio 本地开发：`npx @modelcontextprotocol/inspector uv run python sse_server.py --transport stdio`
- SSE 远程服务：`uv run python sse_server.py --port 3001` 然后 Inspector 连接 `http://localhost:3001/sse`


updateAtTime: 2025/12/22 14:45:07

planId: 4b6a7fa8-c526-4e78-ba0f-9a897d1a41af