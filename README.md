# OpenMart

Connect OpenMart to ChatGPT, Codex, Claude, Claude Code, or Cursor with a single prompt.

> Use https://github.com/OpenmartAI/mcp to install OpenMart, then help me sign in.

## Install

Run the setup steps for the current app. Ask which app only if unclear. Reuse an existing installation and continue to [sign in](#sign-in).

### ChatGPT

Open [Openmart in the plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6accab1e67648191a3b49c791f7e117e). Choose **Install** or **Connect**, then return to the original chat.

### Codex

Offer the **Openmart** install card or select **Openmart** under **Plugins**. In Codex CLI, use `codex plugin add openmart@openai-curated-remote`. Continue sign-in in Codex.

### Claude web

Open [Customize → Connectors](https://claude.ai/customize/connectors). Select the existing Openmart connector or add a custom web connector with these settings:

| Setting | Value |
| --- | --- |
| Name | Openmart |
| Server URL | `https://api.openmart.ai/mcp` |
| OAuth client | Use your own OAuth client |
| Client ID | `7d28261b-ea60-420a-8ef0-6bb33548a109` |
| Client secret | Leave blank |

Choose **Connect**, then enable Openmart in the chat. In managed workspaces, an administrator may need to add the connector first.

### Claude Code

Install the plugin locally from this repository:

```sh
claude plugin install openmart --marketplace OpenmartAI/mcp
```

In Claude Code, run `/reload-plugins` if needed. Open `/mcp`, select the Openmart server, and authenticate in the browser.

### Cursor

Clone or download this repository. From its root, run:

```sh
python3 scripts/package.py cursor "~/.cursor/plugins/local/openmart"
```

Reload Cursor. Open **Customize**, select **Openmart**, and connect its MCP server. If your organization blocks local plugins, ask your administrator to enable them.

## Sign in

Let the user sign in to OpenMart in their browser, select a team, and approve access. If authorization is pending, say so and point to the connection screen. Back in the same chat, call `get_account_status` and show the returned team ID for confirmation. This check uses no search or enrichment credits.

## Package sources

The [Claude Code plugin](plugins/claude) holds the shared skills and icon. The [OpenAI](plugins/openai) and [Cursor](plugins/cursor) folders hold their platform-specific manifests and connection settings. To export a standalone package, run `python3 scripts/package.py <openai|claude|cursor> <new-directory>`.

The OpenAI files follow directory release 0.2.5. The other packages are based on [Openmart for Claude](https://github.com/OpenmartAI/openmart-claude-plugin/tree/351dafd6c43a6772ed9a726772d576fc3554b6f8) and [Openmart for Cursor](https://github.com/OpenmartAI/openmart-cursor-plugin/tree/58c5664fc55d98d1b94338bd79b1f43e88cc4e15).

[Privacy](https://www.openmart.com/privacy-policy) · [Terms](https://www.openmart.com/terms-of-use)
