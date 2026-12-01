# MCP GitHub Copilot Client

This Python example connects to the GitHub Copilot MCP server over Streamable HTTP, lists the tools exposed by the server, and calls `search_repositories`.

## Prerequisites

- Python 3.10 or newer
- A GitHub personal access token with access to the GitHub Copilot MCP endpoint

## Installation

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install .
```

## Configuration

Create a GitHub personal access token (PAT) in [GitHub token settings](https://github.com/settings/personal-access-tokens). Choose an expiration and grant only the permissions needed by the tools you plan to use. This example only searches repositories.

```bash
read -s GITHUB_TOKEN
export GITHUB_TOKEN
```

Paste the token when prompted by `read` and press Enter; the input will not be displayed. Keep the token secret and do not commit it to the repository.

## Usage

After installation, run:

```bash
mcp-client
```

You can also run the source module directly:

```bash
python py/mcp_client.py
```

The client initializes an MCP session, prints each available tool name and description, and searches for Python repositories related to MCP.
