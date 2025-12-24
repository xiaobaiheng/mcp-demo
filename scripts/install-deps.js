#!/usr/bin/env node

import { spawn } from 'child_process';
import { existsSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const requirementsPath = join(__dirname, '..', 'requirements.txt');

console.log('📦 Installing Python dependencies...\n');

// 检查 requirements.txt 是否存在
if (!existsSync(requirementsPath)) {
  console.error('❌ Error: requirements.txt not found');
  process.exit(1);
}

// 尝试使用 pip3 安装
function installWithPip(pipCmd) {
  return new Promise((resolve, reject) => {
    const install = spawn(pipCmd, ['install', '-r', requirementsPath], {
      stdio: 'inherit'
    });

    install.on('close', (code) => {
      if (code === 0) {
        console.log('\n✅ Python dependencies installed successfully!');
        resolve();
      } else {
        reject(new Error(`Failed to install dependencies (exit code: ${code})`));
      }
    });

    install.on('error', (err) => {
      reject(err);
    });
  });
}

// 检测并安装
async function install() {
  const pipCommands = ['pip3', 'pip'];
  
  for (const cmd of pipCommands) {
    try {
      await installWithPip(cmd);
      return;
    } catch (err) {
      console.log(`⚠️  ${cmd} not available, trying next...`);
      continue;
    }
  }
  
  console.error('\n❌ Error: Could not install Python dependencies');
  console.error('Please install pip3 manually or run:');
  console.error(`  pip3 install -r ${requirementsPath}`);
  process.exit(1);
}

// 检查是否在 CI 环境中，如果是则跳过安装
if (process.env.CI || process.env.SKIP_PYTHON_DEPS) {
  console.log('⏩ Skipping Python dependencies installation (CI environment)');
  process.exit(0);
}

install().catch((err) => {
  console.error('\n❌ Installation failed:', err.message);
  process.exit(1);
});
