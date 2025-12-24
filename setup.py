#!/usr/bin/env python
"""
Setup script for todo-manager-mcp
"""
from setuptools import setup, find_packages

# Read long description from README
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="todo-manager-mcp",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Todo Manager MCP Server for Claude Desktop and other MCP clients",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/todo-manager-mcp",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.10",
    install_requires=[
        "mcp>=1.0.0",
    ],
    extras_require={
        "dev": [
            "mcp[cli]>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "todo-manager-mcp=todo_manager_mcp.main:main",
        ],
    },
    include_package_data=True,
)
