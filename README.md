# LightningChart Python MCP Server

Give AI coding agents the LightningChart Python instructions they need before
they write charting code.

This MCP server is for developers using Claude Code, Cursor, Cline, Roo Code,
Codex, Windsurf, or any other MCP-compatible coding agent to build
LightningChart Python charts, dashboards, and data visualizations.

**For latest user guides on LightningChart Python and AI, please refer to the [Developer Documentation](https://lightningchart.com/python-charts/docs/)**

## Why This Exists

AI agents often produce broken LightningChart Python code because they mix it
with Matplotlib, Plotly, LightningChart JS, old API versions, or guessed method
signatures. This server gives the agent a reliable starting point:

- official agent instructions maintained by the LightningChart Python maintainers
- links to the LLM-friendly documentation and API indexes
- common mistakes and outdated assumptions agents should avoid
- license key setup the way LightningChart Python expects it

## Setup

The server runs locally over STDIO. The easiest way to run it is with
[uv](https://docs.astral.sh/uv/): `uvx` downloads and runs the package, like
`npx` does for Node.

Many clients have a UI for adding a custom MCP server. Use these values:

```text
Name: lightningchart-python
Transport: STDIO
Command: uvx
Arguments: lightningchart-mcp-server@latest
Environment variables: leave empty
```

If your client uses a JSON config file instead, use the equivalent config:

```json
{
  "mcpServers": {
    "lightningchart-python": {
      "command": "uvx",
      "args": ["lightningchart-mcp-server@latest"]
    }
  }
}
```

Example via Claude Code CLI:

```shell
claude mcp add lightningchart-python -- uvx lightningchart-mcp-server@latest
```

Without uv, install it with pip and use the installed command instead:

```shell
pip install lightningchart-mcp-server
claude mcp add lightningchart-python -- lightningchart-mcp-server
```

Restart or reload your MCP client after adding the config. Then start a new
chat/session in a Python project and ask for charting work normally:

```text
Add a real-time LightningChart Python line chart that streams sensor data.
```

```text
Review this LightningChart Python chart and fix any incorrect API usage.
```

```text
Convert this Matplotlib plot to LightningChart Python.
```

In clients that show tool activity, you should see the agent call
`get_lightningchart_python_context` when it decides it needs LightningChart
Python guidance. If it doesn't, add one sentence to your prompt:

```text
Use the LightningChart Python MCP server for guidance.
```

## How To Verify It Helped

Good signs after the tool call:

- it reads the LightningChart Python LLM documentation indexes instead of guessing APIs
- it uses `pip install lightningchart` and `import lightningchart as lc`
- it sets the license key with `lc.set_license(...)` from an environment variable or secrets file
- it uses `chart.open(live=True)` for real-time charts

## Troubleshooting

- confirm the MCP config was added to the correct client
- restart or reload the client after changing MCP config
- check that `uvx lightningchart-mcp-server@latest` starts without errors in a terminal (it then waits silently for MCP messages; stop it with Ctrl+C)
- check that the client lists a `lightningchart-python` server with the tool `get_lightningchart_python_context`

## Development

Edit the guidance in `src/lightningchart_mcp_server/context.md`. To try local
changes, point your MCP client at the local folder:

```shell
claude mcp add lightningchart-python-dev -- uvx --from ./mcp-server lightningchart-mcp-server
```

New versions are published to PyPI automatically by GitHub Actions when the
version in `pyproject.toml` changes on `master`.

## License

This MCP server is licensed under the MIT License.

LightningChart Python is separate proprietary software with its own licensing
terms: https://lightningchart.com/python-charts/
