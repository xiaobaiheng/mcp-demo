"""
Todo Manager MCP Server

A Model Context Protocol (MCP) server for managing todo items.
Compatible with Claude Desktop, Cline, and other MCP clients.
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from .__main__ import TodoManager, add_todo, list_todos, complete_todo

__all__ = [
    "TodoManager",
    "add_todo",
    "list_todos",
    "complete_todo",
]
