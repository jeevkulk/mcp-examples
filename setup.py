from setuptools import setup


setup(
    name="mcp-github-copilot-client",
    version="0.1.0",
    description="Example MCP client for the GitHub Copilot MCP server",
    py_modules=["mcp_client"],
    package_dir={"": "py"},
    python_requires=">=3.10",
    install_requires=["mcp>=2.3.0"],
    entry_points={
        "console_scripts": [
            "mcp-client=mcp_client:cli",
        ],
    },
)
