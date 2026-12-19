# Dariosky AI plugins

Connect your AI assistant to your own wellness and finance records. Each plugin connects directly to the product over MCP. Sign in with your existing account and choose which permissions to grant.

| Plugin | What you can ask | Downloads |
| --- | --- | --- |
| <img src="plugins/otto/assets/icon.png" width="48" alt=""> **[Otto](plugins/otto)** | Talk through your week and explore patterns in your sleep, eating habits and energy. | [OpenAI ZIP](https://github.com/dariosky/ai-plugins/releases/download/otto-v1.0.2/otto-1.0.2.zip) · [Claude ZIP](https://github.com/dariosky/ai-plugins/releases/download/otto-v1.0.2/otto-1.0.2-claude.zip) · [All files](https://github.com/dariosky/ai-plugins/releases/tag/otto-v1.0.2) |
| <img src="plugins/dindi/assets/icon.png" width="48" alt=""> **[Dindi](plugins/dindi)** | Review spending, investments and your share of trip expenses. Read-only. | [OpenAI ZIP](https://github.com/dariosky/ai-plugins/releases/download/dindi-v1.0.0/dindi-1.0.0.zip) · [Claude ZIP](https://github.com/dariosky/ai-plugins/releases/download/dindi-v1.0.0/dindi-1.0.0-claude.zip) · [All files](https://github.com/dariosky/ai-plugins/releases/tag/dindi-v1.0.0) |

## Install

Add the marketplace once, then run the install command for whichever plugin you want.

### Codex

```sh
codex plugin marketplace add dariosky/ai-plugins
codex plugin add otto@dariosky
codex plugin add dindi@dariosky
```

### Claude Code

```text
/plugin marketplace add dariosky/ai-plugins
/plugin install otto@dariosky
/plugin install dindi@dariosky
```

### ChatGPT, Claude and other MCP clients

Where your client supports custom remote MCP connections, choose Streamable HTTP and OAuth. Use the URL below, then follow the sign-in prompt. Availability depends on your plan and workspace settings.

| Service | Server | Access |
| --- | --- | --- |
| [Otto](https://otto.dariosky.it) | `https://otto.dariosky.it/mcp` | Read wellness records. Creating, editing and deleting require additional consent. [Privacy](https://otto.dariosky.it/privacy) |
| [Dindi](https://dindi.dariosky.it) | `https://dindi.dariosky.it/mcp` | Read financial records, including accounts and trips shared with you. [Privacy](https://dindi.dariosky.it/privacy) |

Tool results are shared with the AI client you authorize. Review its privacy settings before connecting. Revoke access from **Connected apps** in the product settings.

## Directory availability

This GitHub marketplace is independently distributed. Official OpenAI, Claude and MCP Registry listings are pending submission. The OpenAI ZIPs are developer upload packages.

[Support](docs/support.md) · [Publishing](docs/publishing.md) · [Add a plugin](docs/adding-a-plugin.md) · [MIT license and artwork terms](LICENSE)
