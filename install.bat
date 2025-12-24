@echo off
REM Todo Manager MCP 安装脚本 (Windows)

echo ================================
echo Todo Manager MCP 安装程序
echo ================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到 Python
    echo 请先安装 Python 3.10 或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 获取 Python 版本
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] 检测到 Python %PYTHON_VERSION%
echo.

REM 获取脚本所在目录
set SCRIPT_DIR=%~dp0
set SCRIPT_DIR=%SCRIPT_DIR:~0,-1%
echo [OK] 项目目录: %SCRIPT_DIR%
echo.

REM 安装依赖
echo 正在安装依赖...
python -m pip install mcp

if errorlevel 1 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)

echo [OK] 依赖安装成功
echo.

REM Claude Desktop 配置文件路径
set CONFIG_DIR=%APPDATA%\Claude
set CONFIG_FILE=%CONFIG_DIR%\claude_desktop_config.json
set MAIN_PY_PATH=%SCRIPT_DIR%\main.py

echo ================================
echo 配置 Claude Desktop
echo ================================
echo.
echo 配置文件位置: %CONFIG_FILE%
echo.

REM 创建配置目录（如果不存在）
if not exist "%CONFIG_DIR%" mkdir "%CONFIG_DIR%"

REM 转换路径中的反斜杠为正斜杠（JSON 格式要求）
set MAIN_PY_PATH_JSON=%MAIN_PY_PATH:\=/%

REM 检查配置文件是否存在
if exist "%CONFIG_FILE%" (
    echo 检测到现有配置文件
    echo.
    echo 请选择操作:
    echo 1^) 备份并替换配置
    echo 2^) 手动配置 ^(显示配置内容后退出^)
    echo.
    set /p choice="请输入选项 (1/2): "
    
    if "!choice!"=="1" (
        echo.
        echo 正在备份原配置...
        set BACKUP_FILE=%CONFIG_FILE%.backup.%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%
        set BACKUP_FILE=!BACKUP_FILE: =0!
        copy "%CONFIG_FILE%" "!BACKUP_FILE!" >nul
        echo [OK] 备份已保存到: !BACKUP_FILE!
        echo.
        goto :write_config
    ) else if "!choice!"=="2" (
        goto :show_config
    ) else (
        echo 无效选项
        pause
        exit /b 1
    )
) else (
    echo 创建新配置文件...
    goto :write_config
)

:write_config
echo 正在写入配置...
(
    echo {
    echo   "mcpServers": {
    echo     "todo-manager": {
    echo       "command": "python",
    echo       "args": ["%MAIN_PY_PATH_JSON%"]
    echo     }
    echo   }
    echo }
) > "%CONFIG_FILE%"
echo [OK] 配置已更新
goto :done

:show_config
echo.
echo 请手动添加以下配置到 %CONFIG_FILE%:
echo.
echo {
echo   "mcpServers": {
echo     "todo-manager": {
echo       "command": "python",
echo       "args": ["%MAIN_PY_PATH_JSON%"]
echo     }
echo   }
echo }
echo.
pause
exit /b 0

:done
echo.
echo ================================
echo 安装完成！
echo ================================
echo.
echo 下一步:
echo 1. 重启 Claude Desktop
echo 2. 在 Claude 中尝试说: "帮我添加一个待办事项: 测试 MCP"
echo 3. 待办事项将保存在: %USERPROFILE%\.mcp_todos.html
echo.
echo 提示: 你可以直接用浏览器打开该文件查看待办列表
echo.
pause
