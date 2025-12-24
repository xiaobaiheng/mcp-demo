#!/usr/bin/env node

import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import { existsSync } from 'fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// 获取 Python 脚本的路径
const scriptPath = join(__dirname, '..', 'simple_mcp_http.py');

// 检查 Python 脚本是否存在
if (!existsSync(scriptPath)) {
  console.error('❌ Error: simple_mcp_http.py not found');
  process.exit(1);
}

// 检查 Python 是否安装
function checkPython() {
  const pythonCommands = ['python3', 'python'];
  
  for (const cmd of pythonCommands) {
    try {
      const result = spawn(cmd, ['--version'], { stdio: 'pipe' });
      result.on('close', (code) => {
        if (code === 0) {
          startServer(cmd);
          return;
        }
      });
      return;
    } catch (e) {
      continue;
    }
  }
  
  console.error('❌ Error: Python 3 is required but not found');
  console.error('Please install Python 3: https://www.python.org/downloads/');
  process.exit(1);
}

// 启动服务
function startServer(pythonCmd) {
  console.log('🚀 Starting Simple MCP HTTP Service...\n');
  
  const server = spawn(pythonCmd, [scriptPath], {
    stdio: 'inherit',
    cwd: dirname(scriptPath)
  });

  // 处理进程退出
  server.on('close', (code) => {
    if (code !== 0) {
      console.error(`\n❌ Server exited with code ${code}`);
      process.exit(code);
    }
  });

  // 处理 Ctrl+C
  process.on('SIGINT', () => {
    console.log('\n\n👋 Shutting down server...');
    server.kill('SIGINT');
    process.exit(0);
  });
}

// 启动检查
checkPython();
