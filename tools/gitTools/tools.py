from datetime import datetime
import os
import logging
from google.adk.tools.mcp_tool import MCPToolset, StreamableHTTPConnectionParams
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- Token validation (fail fast if not set) ---
github_token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
if not github_token:
    raise ValueError("Missing GITHUB_PERSONAL_ACCESS_TOKEN in .env file")

# --- Environment flexibility: allow overriding MCP URL ---
mcp_url = os.getenv("MCP_URL", "https://api.githubcopilot.com/mcp/")

# --- Future-proof tool grouping ---
TOOL_CATEGORIES = {
    # --- Repository tools ---
    "repos": [
        "search_repositories",   # search repos by query
        "get_file_contents",     # fetch file content
        "list_commits",          # list commits
        "list_branches",         # list branches
    ],

    # --- Pull Request tools ---
    "prs": [
        "list_pull_requests",    # list PRs in a repo
        "search_pull_requests",  # search PRs
        "get_pull_request",      # get PR details
        "get_pull_request_diff", # get PR diff
        "get_pull_request_files",# get PR changed files
        "get_pull_request_status", # get merge/build status of PR
    ],

    # --- Discussion tools ---
    "discussions": [
        "list_discussions",          # list all discussions in a repo
        "list_discussion_categories",# get discussion categories
        "get_discussion",            # fetch discussion content
        "get_discussion_comments",   # fetch comments in a discussion
    ],
}

# Flatten the dict into a single tool filter list
tool_filter = [tool for tools in TOOL_CATEGORIES.values() for tool in tools]

# --- MCP Toolset configuration ---
mcp_tools = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url=mcp_url,
        headers={
            "Authorization": f"Bearer {github_token}",
        },
    ),
    tool_filter=tool_filter,
)

# --- Optional logging for debugging ---
logging.basicConfig(level=logging.INFO)
logging.info(f"Loaded MCP toolset with {len(mcp_tools.tool_filter)} tools: {mcp_tools.tool_filter}")
