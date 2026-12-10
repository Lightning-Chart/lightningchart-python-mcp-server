"""MCP server that gives AI agents LightningChart Python source-of-truth guidance."""

from functools import cache
from importlib.metadata import version
from importlib.resources import files

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

TOOL_NAME = 'get_lightningchart_python_context'
PACKAGE_NAME = 'lightningchart-mcp-server'

mcp = MCPServer(name=PACKAGE_NAME, title='LightningChart Python MCP Server', version=version(PACKAGE_NAME))


@cache
def get_context() -> str:
    body = files(__package__).joinpath('context.md').read_text(encoding='utf-8').strip()
    return f'# LightningChart Python Agent Context\n\n{body}'


@mcp.tool(
    name=TOOL_NAME,
    description=(
        'Get essential context for working with LightningChart Python (the `lightningchart` '
        'PyPI package, LCPY) before writing chart or data visualization code. Call this at the '
        'start of any Python task involving LightningChart, charts, dashboards, real-time data, '
        'large datasets, 3D, maps or scientific visualization.'
    ),
    annotations=ToolAnnotations(
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=False,
    ),
)
def get_lightningchart_python_context() -> str:
    return get_context()


def main() -> None:
    mcp.run()


if __name__ == '__main__':
    main()
