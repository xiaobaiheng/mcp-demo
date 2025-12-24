### 构建MCP Server启动模板 ###
在main.py中使用FastMCP创建一个简洁的MCP Server模板，包含示例工具、资源和提示词，完全兼容mcp-inspector进行测试和调试

## 实现步骤

### 1. 选择实现方式
使用 **FastMCP** 框架实现服务器：
- FastMCP 完全兼容 MCP 协议和 mcp-inspector
- 自动处理 `list_tools` 和 `call_tool` 等底层协议请求
- 开发效率更高，代码更简洁
- 使用装饰器即可快速定义工具、资源和提示词

### 2. 编写MCP Server主体代码
在 `main.py` 中实现基础结构：

- 导入 FastMCP：`from mcp.server.fastmcp import FastMCP`
- 创建服务器实例：`mcp = FastMCP("Demo Server")`
- FastMCP 会自动实现 `list_tools()` 和 `call_tool()` 的处理逻辑

### 3. 实现示例工具（Tools）
使用装饰器定义 2-3 个示例工具函数：

- **计算工具**：使用 `@mcp.tool()` 装饰器定义加法函数
  - 函数名：`add`
  - 参数：a: int, b: int
  - 返回：int（两数之和）
  - 添加完整的类型注解和文档字符串

- **文本工具**：定义字符串反转函数
  - 函数名：`reverse_string`
  - 参数：text: str
  - 返回：str（反转后的字符串）

- **时间工具**：获取当前时间
  - 函数名：`get_current_time`
  - 无参数
  - 返回：str（格式化的时间字符串）

注意：FastMCP 会自动从函数签名和文档字符串生成工具的 JSON Schema

### 4. 实现示例资源（Resources）
使用装饰器定义动态资源：

- 使用 `@mcp.resource()` 装饰器
- 定义 URI 模式，如：`greeting://{name}`
- 实现资源处理函数
  - 接收 URI 中的参数（如 name）
  - 返回格式化的文本内容
- FastMCP 会自动处理资源的注册和访问

### 5. 实现示例提示词（Prompts）
可选：添加交互模板

- 使用 `@mcp.prompt()` 装饰器
- 定义提示词函数，如：`review_code`
- 接收参数并返回格式化的提示词文本
- 支持参数化的提示词生成

### 6. 配置服务器运行入口（可选）
FastMCP 支持两种运行方式：

**方式1：直接使用 mcp dev（推荐）**
- 无需添加额外代码
- 运行：`mcp dev main.py`
- FastMCP 会自动处理所有底层细节

**方式2：添加主函数（用于自定义运行）**
- 添加 `if __name__ == "__main__":` 入口
- 可以自定义传输方式或其他配置

### 7. 测试验证
使用 mcp-inspector 进行测试：

- **启动开发模式**：
  ```bash
  mcp dev main.py
  ```
  - 命令会自动启动 MCP Inspector
  - 在浏览器打开 http://localhost:6274
  - 支持热重载，修改代码后自动更新

- **Inspector 连接配置**：
  - Transport Type: STDIO
  - Command: python
  - Arguments: main.py
  - 点击 Connect 连接服务器

### 8. 功能验证
在 Inspector 中完整测试：

**测试工具（Tools）**
- 切换到 Tools 标签页
- 点击 "List Tools" 查看所有工具
  - 验证工具名称、描述、参数 schema 是否正确
- 测试 `add` 工具：
  - 输入 a=10, b=20
  - 验证返回结果为 30
- 测试其他工具，确认功能正常

**测试资源（Resources）**
- 切换到 Resources 标签页
- 点击 "List Templates" 查看资源模板
- 访问 `greeting://Alice`
- 验证返回内容为 "Hello, Alice!"

**测试提示词（Prompts）**
- 切换到 Prompts 标签页
- 点击 "List Prompts" 查看可用提示词
- 选择提示词并输入参数
- 验证生成的提示词内容

### 9. 添加文档说明
更新 `README.md`：

- 项目简介：基于 FastMCP 的 MCP Server 模板
- 功能列表：列出所有实现的工具、资源和提示词
- 启动方式：
  - 开发模式：`mcp dev main.py`
  - 生产模式：`python main.py`（如果实现了主函数）
- Inspector 使用说明
- 如何添加新工具的示例代码

### 10. 扩展建议
为用户提供扩展指导：

- 如何添加新工具：复制现有工具装饰器模式
- 如何定义复杂的参数 schema
- 如何处理异步操作
- 如何集成外部 API 或数据源

## 关键技术点

### FastMCP 的优势
1. **自动协议处理**：自动实现 `list_tools`、`call_tool` 等协议方法
2. **类型安全**：从 Python 类型注解自动生成 JSON Schema
3. **简洁语法**：使用装饰器即可定义功能
4. **热重载支持**：开发模式下修改代码自动更新
5. **完全兼容**：100% 兼容 MCP 协议和 mcp-inspector

### 装饰器用法
```python
@mcp.tool()
def tool_name(param: type) -> return_type:
    """工具描述"""
    # 实现逻辑
    pass
```

### 文档字符串的重要性
- FastMCP 使用文档字符串作为工具描述
- 文档字符串会显示在 Inspector 中
- 应该清晰描述工具的功能和参数

### mcp-inspector 兼容性
- FastMCP 完全兼容 mcp-inspector
- 所有工具、资源、提示词都可以在 Inspector 中测试
- 支持实时查看调用结果和错误信息

## 预期效果

完成后，用户可以：
1. 通过 `mcp dev main.py` 一键启动服务器和 Inspector
2. 在浏览器中可视化测试所有功能
3. 代码简洁，只需关注业务逻辑
4. FastMCP 自动处理所有 MCP 协议细节
5. 完全兼容 mcp-inspector 进行调试
6. 基于简洁的装饰器模式快速扩展新功能

updateAtTime: 2025/12/19 17:14:01

planId: 8ba8c15c-0ba5-4c05-bebf-900ef3e81b22