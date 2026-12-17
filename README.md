<p align="center">
  <img src="shared/assets/icon.png" alt="Openmart logo" width="72" height="72">
</p>

<h1 align="center">Openmart MCP</h1>

<p align="center">Connect Openmart to ChatGPT, Claude, Grok, Muse, Perplexity, and other AI apps with a link or one prompt.</p>

## Install with a link

- **ChatGPT:** [Install Openmart in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6accab1e67648191a3b49c791f7e117e)
- **Claude:** [Add Openmart to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Openmart&connectorUrl=https%3A%2F%2Fapi.openmart.ai%2Fmcp)

Confirm in the app, then sign in to Openmart.

## Or paste this into your AI chat

This works in ChatGPT, Codex, Claude, Claude Code, Grok, Grok Bot, Grok Build(Cursor), Muse, and Perplexity.

```text
Use https://github.com/OpenmartAI/mcp
to install Openmart, then help me sign in.
```

With Openmart MCP, you can find local businesses, research companies, and look up contact details for decision-makers.

<details>
<summary><h2>Setup by platform</h2></summary>

Use the app running this chat. If the app is unclear, ask which one to use. After setup, or if Openmart is already installed, [sign in and verify your team](#sign-in-and-verify-your-team).

Apps that add a remote MCP server use the server URL below. Openmart uses OAuth 2.1 with dynamic client registration (DCR), so no client ID or API key is needed.

```text
https://api.openmart.ai/mcp
```

### ChatGPT

Send the user the ChatGPT link under [Install with a link](#install-with-a-link). They choose **Install** or **Connect**, then return to the original chat. If the page shows **Try in chat**, Openmart is already installed.

### Codex

Offer the **Openmart** install card or select **Openmart** under **Plugins**. In Codex CLI, use `codex plugin add openmart@openai-curated-remote`. Continue sign-in in Codex.

### Claude web

Call `get_account_status` if available in this chat. If it returns a team ID, show it and finish. Reuse Openmart in **Your plugins** if present. Select **Connect** if it needs sign-in, or enable it in this chat if already connected.

For a new connector, send the user the Claude link under [Install with a link](#install-with-a-link). If a workspace owner must add it, send the [owner setup link](https://claude.ai/admin-settings/connectors?modal=add-custom-connector&connectorName=Openmart&connectorUrl=https%3A%2F%2Fapi.openmart.ai%2Fmcp) instead. The form opens with `https://api.openmart.ai/mcp` filled in. The user selects **Continue**, then **Confirm and add**, and signs in. If sign-in does not start, they select **Connect** on Openmart.

If your tools can edit the user's signed-in Claude settings, open the form for them. The form should show **Automatic registration (DCR)** under **OAuth client**; do not ask the user for a client ID.

Once Openmart is enabled in this chat, [verify the team](#sign-in-and-verify-your-team).

If the form says a connector with this URL already exists, reuse the Openmart entry in **Your plugins**. If the link opens **Plugins** without a form, check **Your plugins**. If Openmart is missing, use **Add → Add custom connector** with the server URL above. If adding is disabled, report the restriction.

### Claude Code

Install the plugin from this repository.

```sh
claude plugin install openmart --marketplace OpenmartAI/mcp
```

In Claude Code, run `/reload-plugins` if needed. Open `/mcp`, select the Openmart server, and authenticate in the browser.

### Grok

Send the user to [Grok connectors](https://grok.com/connectors). They choose **New Connector**, then **Custom**, enter the server URL, and sign in. In Grok Business or Enterprise, a team admin must add the connector in the cloud console first.

### Grok Bot

Search **Connect apps** for Openmart and add it if it is listed. Otherwise add the remote MCP server by its URL, then let the user sign in.

To add it by hand in the desktop app, the user opens **Connect apps** and chooses **Add a custom connector**. They enter the name `Openmart`, pick **Remote HTTPS**, enter the server URL, leave **Client ID** blank, and choose **Add plugin**.

<a id="cursor"></a>

### Grok Build(Cursor)

Check **Customize** for Openmart first. Reuse the installed plugin, or add it from **Browse Marketplace** if your personal or team marketplace lists it.

If Openmart is unavailable there, clone this repository and run the local installer from its root.

```sh
python3 plugins/cursor/install.py
```

Reload Grok Build after a local install. Under **Customize → MCPs**, select **Sign In** for `openmart` if needed, then [verify your team](#sign-in-and-verify-your-team). If your organization blocks local imports, ask your administrator for access.

### Muse

Connect Openmart under **Settings → Connectors** if it is listed. Otherwise create a Custom Connector for the remote MCP server at the server URL. It uses Streamable HTTP and OAuth 2.1 with PKCE, so do not ask for an API key or client ID. Let the user sign in to Openmart in the browser.

### Perplexity

Send the user to **Plugins** in the sidebar, or to [perplexity.ai/plugins](https://www.perplexity.ai/plugins). They choose **Add custom → Import plugin or skill from GitHub**, paste the folder URL below, and select **Import**. On the `openmart` plugin page they select **Connect** to sign in. This works on the Free plan too.

```text
https://github.com/OpenmartAI/mcp/tree/main/plugins/perplexity
```

The Free plan does not offer **Add MCP connector**. Where **Add custom** shows it, the user can instead choose **Add MCP connector → Remote**, enter the name `Openmart` and the MCP server URL, tick the acknowledgement, and select **Add as plugin**, then **Connect**. In an organization, an administrator must first allow members to add custom connectors.

Perplexity calls Openmart in **Computer** sessions only, not in **Search**. Have the user switch the composer to **Computer** before you [verify the team](#sign-in-and-verify-your-team).

### Other apps

Add the server URL as a remote MCP server over Streamable HTTP. The app registers itself with Openmart when the user signs in.

### Sign in and verify your team

Let the user sign in to Openmart in their browser, select a team, and approve access. If authorization is pending, say so and point to the connection screen. Back in the same chat, call `get_account_status` and show the returned team ID for confirmation. This check uses no search or enrichment credits.

### Package sources and builds

Every plugin includes the [shared skills and assets](shared). Each platform owns its manifest and MCP settings in [Claude Code](plugins/claude), [Grok Build(Cursor)](plugins/cursor), or [OpenAI](plugins/openai).

Perplexity imports [plugins/perplexity](plugins/perplexity) from GitHub as it is, so that folder is the whole plugin: a manifest and the MCP settings, without the shared skills. Perplexity does not follow a symlink to them.

- Keep `name` in lowercase. Perplexity rejects `Openmart`, and it reads no display name from the files, so it lists the plugin as `openmart`.
- Keep the `$schema` in `mcp.json` at Agent Plugins 1.0.0. With 1.1.0 the import still succeeds, but Perplexity adds no connector and shows no warning.

To export a standalone package, run `python3 scripts/package.py <openai|claude|cursor> <new-directory>`. After editing the Claude configuration or the root license, run `python3 scripts/refresh_marketplace.py` to refresh the files for direct Claude Code installs.

The OpenAI files follow directory release 0.2.5. The other packages are based on [Openmart for Claude](https://github.com/OpenmartAI/openmart-claude-plugin/tree/351dafd6c43a6772ed9a726772d576fc3554b6f8) and [Openmart for Cursor](https://github.com/OpenmartAI/openmart-cursor-plugin/tree/58c5664fc55d98d1b94338bd79b1f43e88cc4e15).

</details>

<details>
<summary><h2>Data sources, legal basis and opt-out</h2></summary>

Openmart returns the name, job title, work email and work phone of people at businesses.

- **Sources:** publicly available sources, such as business websites, public business listings and directories, and public professional profiles, plus licensed third-party data providers.
- **Legal basis:** legitimate interests (GDPR and UK GDPR Art. 6(1)(f)): enabling businesses to find and contact other businesses. We limit the data to professional information, and anyone can opt out at any time. In the US, we handle this data in line with applicable state privacy laws.
- **Opt-out and removal:** if you are listed and want your data removed, submit a request at https://app.termly.io/dsar/ffb30ea3-4527-42fe-8961-da59d6ade1ba or email privacy@openmart.ai. We remove your data and keep it out of future results.

</details>

[Markdown source](README.md?raw=true) · [Privacy](https://www.openmart.com/privacy-policy) · [Terms](https://www.openmart.com/terms-of-use)
