#!/usr/bin/env node

/**
 * Simple MCP HTTP Service
 * 
 * This is a Node.js wrapper for the Python-based MCP HTTP service.
 * It provides a convenient way to start the service via npm.
 */

import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

/**
 * Start the MCP HTTP service
 * @param {Object} options - Service options
 * @param {number} options.port - Port number (default: 8000)
 */
export function startService(options = {}) {
  const { port = 8000 } = options;
  
  const scriptPath = join(__dirname, 'simple_mcp_http.py');
  
  // Start Python service
  const server = spawn('python3', [scriptPath], {
    stdio: 'inherit',
    env: {
      ...process.env,
      PORT: port.toString()
    }
  });

  return server;
}

/**
 * Get service configuration
 */
export function getConfig() {
  return {
    name: 'Simple MCP HTTP Service',
    version: '1.0.0',
    defaultPort: 8000,
    endpoints: {
      health: '/health',
      sse: '/sse',
      messages: '/messages/'
    }
  };
}

// If running directly (not imported), start the service
if (import.meta.url === `file://${process.argv[1]}`) {
  startService();
}
