<p align="center">
  <img src="shared/assets/icon.png" alt="Openmart logo" width="72" height="72">
</p>

<h1 align="center">Openmart MCP</h1>

<p align="center">Connect Openmart to ChatGPT, Codex, Claude, Claude Code, or Cursor with one prompt.</p>

## Paste this into your AI chat

```text
Use https://github.com/OpenmartAI/mcp
to install Openmart, then help me sign in.
```

With Openmart MCP, you can find local businesses, research companies, and look up contact details for decision-makers.

<details>
<summary><h2>Setup by platform</h2></summary>

Use the app running this chat. If the app is unclear, ask which one to use. After setup, or if Openmart is already installed, [sign in and verify your team](#sign-in-and-verify-your-team).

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

Install the plugin from this repository.

```sh
claude plugin install openmart --marketplace OpenmartAI/mcp
```

In Claude Code, run `/reload-plugins` if needed. Open `/mcp`, select the Openmart server, and authenticate in the browser.

### Cursor

Clone or download this repository, then run the local installer from its root.

```sh
python3 plugins/cursor/install.py
```

Reload Cursor. Open **Customize**, select **Openmart**, and connect its MCP server. If your organization blocks local plugins, ask your administrator to enable them.

### Sign in and verify your team

Let the user sign in to Openmart in their browser, select a team, and approve access. If authorization is pending, say so and point to the connection screen. Back in the same chat, call `get_account_status` and show the returned team ID for confirmation. This check uses no search or enrichment credits.

### Package sources and builds

Every plugin includes the [shared skills and assets](shared). Each platform owns its manifest and MCP settings in [Claude Code](plugins/claude), [Cursor](plugins/cursor), or [OpenAI](plugins/openai).

To export a standalone package, run `python3 scripts/package.py <openai|claude|cursor> <new-directory>`. After editing the Claude configuration or the root license, run `python3 scripts/refresh_marketplace.py` to refresh the files for direct Claude Code installs.

The OpenAI files follow directory release 0.2.5. The other packages are based on [Openmart for Claude](https://github.com/OpenmartAI/openmart-claude-plugin/tree/351dafd6c43a6772ed9a726772d576fc3554b6f8) and [Openmart for Cursor](https://github.com/OpenmartAI/openmart-cursor-plugin/tree/58c5664fc55d98d1b94338bd79b1f43e88cc4e15).

</details>

[Markdown source](README.md?raw=true) · [Privacy](https://www.openmart.com/privacy-policy) · [Terms](https://www.openmart.com/terms-of-use)
