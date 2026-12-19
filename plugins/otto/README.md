# Otto

Talk with Otto about how you’ve been feeling and what’s been happening in your day-to-day life. Otto draws on your wellness stats, activities, journal entries, check-ins and check-ups to help you spot patterns in your sleep, eating habits and energy levels. Try asking, “What did I do differently on the days I felt most rested?”

## Connect

In Claude Code run `/plugin install otto --marketplace dariosky/ai-plugins`.

Follow the [marketplace instructions](https://github.com/dariosky/ai-plugins#install) or add `https://otto.dariosky.it/mcp` as a remote Streamable HTTP server in an OAuth-capable MCP client. Sign in at [Otto](https://otto.dariosky.it) and review the permissions before approving.

Read access (`otto:read`) includes activities, sleep, journal entries and check-ups. Approve `otto:write` to create records or `otto:manage` to edit and delete them only when needed. Deleting a workout also removes its exercises and sets. Approving `offline_access` lets the client refresh its connection. Data returned by tools becomes available to the AI client you authorize.

## Try it

- How has my sleep changed over the last month?
- Compare my running activity this week with last week.
- Save a strength workout for tomorrow at 9 am with two sets of ten squats.

## Disconnect or troubleshoot

In Otto, open **Settings → Connected apps** and revoke the client. Remove the plugin from your AI client as well. If authorization expires, reconnect with the same account. If results are missing, check the selected dates and permissions in Otto.

[Privacy](https://otto.dariosky.it/privacy) · [Terms](https://otto.dariosky.it/terms) · [Support](https://github.com/dariosky/ai-plugins/blob/main/docs/support.md)
