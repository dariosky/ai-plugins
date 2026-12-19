# Dindi

Connect your Dindi account to see where your money went, compare balances and investment performance, and check your share of travel expenses. Includes shared accounts and trips you can access. Dindi cannot move money, trade, change records or provide investment advice.

## Connect

In Claude Code run `/plugin install dindi --marketplace dariosky/ai-plugins`.

Follow the [marketplace instructions](https://github.com/dariosky/ai-plugins#install) or add `https://dindi.dariosky.it/mcp` as a remote Streamable HTTP server in an OAuth-capable MCP client. Sign in at [Dindi](https://dindi.dariosky.it) and review the permissions before approving.

Read access (`dindi:read`) includes shared accounts and trips you can view. The server exposes no write tools. Check the reporting currency and date range when comparing balances or performance. Approving `offline_access` lets the client refresh its connection. Data returned by tools becomes available to the AI client you authorize.

## Try it

- How much did I spend on restaurants last month?
- How are my investments performing this year?
- What was my share of expenses on my last trip?

## Disconnect or troubleshoot

In Dindi, open **User settings → Connected apps** and revoke the client. Remove the plugin from your AI client as well. If authorization expires, reconnect with the same account. If results are missing, check the selected dates and permissions in Dindi.

[Privacy](https://dindi.dariosky.it/privacy) · [Terms](https://dindi.dariosky.it/terms) · [Support](https://github.com/dariosky/ai-plugins/blob/main/docs/support.md)
