<p align="center">
  <img src="plugins/claude/assets/icon.png" alt="OpenMart logo" width="72" height="72">
</p>

<h1 align="center">OpenMart MCP</h1>

<p align="center">Connect OpenMart to ChatGPT, Codex, Claude, Claude Code, or Cursor with one prompt.</p>

## Paste this into your AI chat

```text
Use https://github.com/OpenmartAI/mcp
to install OpenMart, then help me sign in.
```

With OpenMart MCP, you can find local businesses, research companies, and look up contact details for decision-makers.

## Setup by platform

Use the app running the current chat. If the app is unclear, ask which one to use. If Openmart is already installed, continue to the sign-in check below.

<details>
<summary><strong>ChatGPT</strong></summary>

Open [Openmart in the plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6accab1e67648191a3b49c791f7e117e). Choose **Install** or **Connect**, then return to the original chat.

</details>

<details>
<summary><strong>Codex</strong></summary>

Offer the **Openmart** install card or select **Openmart** under **Plugins**. In Codex CLI, use `codex plugin add openmart@openai-curated-remote`. Continue sign-in in Codex.

</details>

<details>
<summary><strong>Claude web</strong></summary>

Open [Customize → Connectors](https://claude.ai/customize/connectors). Select the existing Openmart connector or add a custom web connector with these settings:

| Setting | Value |
| --- | --- |
| Name | Openmart |
| Server URL | `https://api.openmart.ai/mcp` |
| OAuth client | Use your own OAuth client |
| Client ID | `7d28261b-ea60-420a-8ef0-6bb33548a109` |
| Client secret | Leave blank |

Choose **Connect**, then enable Openmart in the chat. In managed workspaces, an administrator may need to add the connector first.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

Install the plugin locally from this repository:

```sh
claude plugin install openmart --marketplace OpenmartAI/mcp
```

In Claude Code, run `/reload-plugins` if needed. Open `/mcp`, select the Openmart server, and authenticate in the browser.

</details>

<details>
<summary><strong>Cursor</strong></summary>

Clone or download this repository. From its root, run:

```sh
python3 scripts/package.py cursor "~/.cursor/plugins/local/openmart"
```

Reload Cursor. Open **Customize**, select **Openmart**, and connect its MCP server. If your organization blocks local plugins, ask your administrator to enable them.

</details>

<details>
<summary><strong>Sign in and verify your team</strong></summary>

Let the user sign in to OpenMart in their browser, select a team, and approve access. If authorization is pending, say so and point to the connection screen. Back in the same chat, call `get_account_status` and show the returned team ID for confirmation. This check uses no search or enrichment credits.

</details>

<details>
<summary><strong>Package sources and builds</strong></summary>

The [Claude Code plugin](plugins/claude) holds the shared skills and icon. The [OpenAI](plugins/openai) and [Cursor](plugins/cursor) folders hold their platform-specific manifests and connection settings. To export a standalone package, run `python3 scripts/package.py <openai|claude|cursor> <new-directory>`.

The OpenAI files follow directory release 0.2.5. The other packages are based on [Openmart for Claude](https://github.com/OpenmartAI/openmart-claude-plugin/tree/351dafd6c43a6772ed9a726772d576fc3554b6f8) and [Openmart for Cursor](https://github.com/OpenmartAI/openmart-cursor-plugin/tree/58c5664fc55d98d1b94338bd79b1f43e88cc4e15).

</details>

[Privacy](https://www.openmart.com/privacy-policy) · [Terms](https://www.openmart.com/terms-of-use)
