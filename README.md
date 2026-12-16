<p align="center">
  <img src="shared/assets/icon.png" alt="Openmart logo" width="72" height="72">
</p>

<h1 align="center">Openmart MCP</h1>

<p align="center">Connect Openmart to ChatGPT, Codex, Claude, Claude Code, or Grok Build(Cursor) with one prompt.</p>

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

Call `get_account_status` if available in this chat. If it returns a team ID, show it and finish. Reuse Openmart in **Your plugins** if present. Select **Connect** if it needs sign-in, or enable it in this chat if already connected.

For a new connector, use [Add Openmart to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Openmart&connectorUrl=https%3A%2F%2Fapi.openmart.ai%2Fmcp). If a workspace owner must add it, use the [owner setup link](https://claude.ai/admin-settings/connectors?modal=add-custom-connector&connectorName=Openmart&connectorUrl=https%3A%2F%2Fapi.openmart.ai%2Fmcp). Both links request a form prefilled with `Openmart` and `https://api.openmart.ai/mcp`.

Choose **Use your own OAuth client**, enter the client ID below, and leave the secret blank. If your tools can edit the user's signed-in Claude settings, fill this in for them. Otherwise, send just the applicable link and these OAuth details.

```text
7d28261b-ea60-420a-8ef0-6bb33548a109
```

The user confirms **Add** and selects **Connect** to sign in. Once Openmart is enabled in this chat, [verify the team](#sign-in-and-verify-your-team).

If the link opens **Plugins** without a form, check **Your plugins**. If Openmart is missing, use **Add → Add custom connector** with the values above. If adding is disabled, report the restriction.

### Claude Code

Install the plugin from this repository.

```sh
claude plugin install openmart --marketplace OpenmartAI/mcp
```

In Claude Code, run `/reload-plugins` if needed. Open `/mcp`, select the Openmart server, and authenticate in the browser.

<a id="cursor"></a>

### Grok Build(Cursor)

Check **Customize** for Openmart first. Reuse the installed plugin, or add it from **Browse Marketplace** if your personal or team marketplace lists it.

If Openmart is unavailable there, clone this repository and run the local installer from its root.

```sh
python3 plugins/cursor/install.py
```

Reload Grok Build after a local install. Under **Customize → MCPs**, select **Sign In** for `openmart` if needed, then [verify your team](#sign-in-and-verify-your-team). If your organization blocks local imports, ask your administrator for access.

### Sign in and verify your team

Let the user sign in to Openmart in their browser, select a team, and approve access. If authorization is pending, say so and point to the connection screen. Back in the same chat, call `get_account_status` and show the returned team ID for confirmation. This check uses no search or enrichment credits.

### Package sources and builds

Every plugin includes the [shared skills and assets](shared). Each platform owns its manifest and MCP settings in [Claude Code](plugins/claude), [Grok Build(Cursor)](plugins/cursor), or [OpenAI](plugins/openai).

To export a standalone package, run `python3 scripts/package.py <openai|claude|cursor> <new-directory>`. After editing the Claude configuration or the root license, run `python3 scripts/refresh_marketplace.py` to refresh the files for direct Claude Code installs.

The OpenAI files follow directory release 0.2.5. The other packages are based on [Openmart for Claude](https://github.com/OpenmartAI/openmart-claude-plugin/tree/351dafd6c43a6772ed9a726772d576fc3554b6f8) and [Openmart for Cursor](https://github.com/OpenmartAI/openmart-cursor-plugin/tree/58c5664fc55d98d1b94338bd79b1f43e88cc4e15).

</details>

## Data sources, legal basis and opt-out

Openmart returns the name, job title, work email and work phone of people at businesses.

- **Sources:** publicly available sources, such as business websites, public business listings and directories, and public professional profiles, plus licensed third-party data providers.
- **Legal basis:** legitimate interests (GDPR and UK GDPR Art. 6(1)(f)): enabling businesses to find and contact other businesses. We limit the data to professional information, and anyone can opt out at any time. In the US, we handle this data in line with applicable state privacy laws.
- **Opt-out and removal:** if you are listed and want your data removed, submit a request at https://app.termly.io/dsar/ffb30ea3-4527-42fe-8961-da59d6ade1ba or email privacy@openmart.ai. We remove your data and keep it out of future results.

[Markdown source](README.md?raw=true) · [Privacy](https://www.openmart.com/privacy-policy) · [Terms](https://www.openmart.com/terms-of-use)
