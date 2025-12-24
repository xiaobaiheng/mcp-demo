### 发布 Todo Manager MCP 服务到 PyPI 和 GitHub ###
将待办事项管理 MCP 服务发布到 PyPI 和 GitHub，让其他用户可以通过 pip 安装使用。包括项目结构调整、GitHub 仓库创建、PyPI 发布等完整流程。


## 任务目标

将 Todo Manager MCP 服务发布到：
1. **GitHub**：开源代码托管，方便协作和版本管理
2. **PyPI**：Python 包索引，用户可通过 `pip install` 安装

## 执行步骤

### 阶段一：调整项目结构为标准 Python 包

#### 1.1 创建包目录结构
- 创建 `todo_manager_mcp/` 目录
- 在目录中创建 `__init__.py`（标记为 Python 包）
- 将 `main.py` 移动到 `todo_manager_mcp/` 目录并重命名为 `__main__.py`
- 或保留为 `main.py` 并在 `__init__.py` 中导入

**调整后的目录结构：**
```
mcp-demo/
├── todo_manager_mcp/          # 新建包目录
│   ├── __init__.py            # 包初始化文件
│   └── __main__.py            # 主程序（原 main.py）
├── pyproject.toml             # 已有
├── setup.py                   # 已有
├── README.md                  # 已有
├── LICENSE                    # 需添加
├── .gitignore                 # 已有
├── install.sh                 # 已有
└── install.bat                # 已有
```

#### 1.2 更新 __init__.py
- 导入主要类和函数
- 设置 `__version__`
- 提供包级别的文档字符串

#### 1.3 调整 pyproject.toml（如有需要）
- 确认 `[project.scripts]` 配置正确
- 验证入口点路径与新结构匹配

### 阶段二：添加必要文件

#### 2.1 创建 LICENSE 文件
- 根据 README 中声明的 MIT License
- 添加标准 MIT 许可证文本
- 包含作者和年份信息

#### 2.2 创建 MANIFEST.in（如需要）
- 指定要包含在分发包中的额外文件
- 如：README.md, LICENSE 等

#### 2.3 更新 README.md
- 添加安装说明（pip install）
- 添加 PyPI 和 GitHub 徽章（发布后）
- 完善使用示例

### 阶段三：本地测试

#### 3.1 构建包
- 运行 `python -m build` 生成分发包
- 检查 `dist/` 目录中的文件

#### 3.2 本地安装测试
- 在虚拟环境中测试安装：`pip install dist/todo_manager_mcp-1.0.0-py3-none-any.whl`
- 验证命令是否可用
- 测试 MCP 服务功能

#### 3.3 使用 MCP Inspector 测试
- 验证工具注册正确
- 测试所有工具功能
- 确保无错误

### 阶段四：创建并配置 GitHub 仓库

#### 4.1 在 GitHub 创建新仓库
- 仓库名建议：`todo-manager-mcp`
- 添加描述："A Todo Manager MCP Server for AI assistants"
- 选择 MIT License
- 不初始化 README（本地已有）

#### 4.2 关联本地仓库
- 初始化 Git：`git init`
- 添加远程仓库：`git remote add origin <GitHub-URL>`
- 添加所有文件：`git add .`
- 提交：`git commit -m "Initial commit: Todo Manager MCP Server"`

#### 4.3 推送到 GitHub
- 推送主分支：`git push -u origin main`
- 验证文件已上传

#### 4.4 完善 GitHub 仓库
- 添加 Topics 标签：`mcp`, `claude`, `todo-manager`, `ai-assistant`
- 编写 GitHub Description
- 可选：添加 About 链接（指向 PyPI 页面）

### 阶段五：发布到 PyPI

#### 5.1 准备 PyPI 账号
- 注册 PyPI 账号：https://pypi.org/account/register/
- 注册 TestPyPI 账号（测试用）：https://test.pypi.org/
- 创建 API Token（在 Account Settings）

#### 5.2 安装发布工具
- 安装 build：`pip install build`
- 安装 twine：`pip install twine`

#### 5.3 先发布到 TestPyPI（测试）
- 构建包：`python -m build`
- 上传到 TestPyPI：`python -m twine upload --repository testpypi dist/*`
- 测试安装：`pip install -i https://test.pypi.org/simple/ todo-manager-mcp`

#### 5.4 正式发布到 PyPI
- 确认测试无误后
- 上传到 PyPI：`python -m twine upload dist/*`
- 或使用 API Token：`python -m twine upload -u __token__ -p <your-token> dist/*`

#### 5.5 验证发布
- 访问 PyPI 页面：`https://pypi.org/project/todo-manager-mcp/`
- 测试安装：`pip install todo-manager-mcp`
- 测试功能

### 阶段六：更新文档和配置

#### 6.1 更新 README.md
- 添加 PyPI 徽章
- 更新安装说明（使用 pip install）
- 添加 GitHub Stars 徽章

#### 6.2 更新 pyproject.toml
- 确认项目 URL 指向 GitHub
- 更新版本号（如有修改）

#### 6.3 创建 GitHub Release
- 在 GitHub 创建 v1.0.0 Release
- 添加 Release Notes（更新日志）
- 附加构建文件（可选）

### 阶段七：使用指南和推广

#### 7.1 创建使用示例
- 在 README 中添加详细的配置示例
- 录制使用演示（可选）

#### 7.2 推广渠道
- 在相关社区分享（Reddit、Twitter、论坛）
- 提交到 MCP 官方服务列表（如有）
- 写博客介绍

## 注意事项

### 关于版本号
- 遵循语义化版本（Semantic Versioning）
- 格式：MAJOR.MINOR.PATCH（如 1.0.0）
- 重大更新递增 MAJOR
- 新功能递增 MINOR
- Bug 修复递增 PATCH

### 关于安全性
- 不要将 API Token 提交到 Git
- 使用环境变量或 `.pypirc` 文件
- 添加 `.pypirc` 到 `.gitignore`

### 关于依赖
- 在 pyproject.toml 中明确指定依赖版本范围
- 避免使用 `>=` 导致不兼容
- 推荐使用 `~=` 或精确版本号

### 测试建议
- 在干净的虚拟环境中测试安装
- 测试不同 Python 版本（3.10, 3.11, 3.12）
- 在不同操作系统测试（macOS, Linux, Windows）

## 发布后的维护

### 版本更新流程
1. 修改代码
2. 更新版本号（pyproject.toml）
3. 更新 CHANGELOG
4. 提交到 GitHub
5. 创建 GitHub Release
6. 重新构建并上传到 PyPI

### 用户反馈处理
- 在 GitHub Issues 回复用户问题
- 收集功能建议
- 修复 Bug 并发布新版本

## 预期结果

完成后用户可以：
1. 通过 `pip install todo-manager-mcp` 安装
2. 在 Claude Desktop 配置中使用：
   ```json
   {
     "mcpServers": {
       "todo-manager": {
         "command": "python",
         "args": ["-m", "todo_manager_mcp"]
       }
     }
   }
   ```
3. 在 GitHub 上查看源码、提交 Issue、参与贡献
4. 通过 PyPI 页面了解项目信息


updateAtTime: 2025/12/24 16:41:10

planId: 8972ac93-60c6-4b5b-b948-03fe6e254066