# Dindi review brief

Use [the publishing checklist](../publishing.md). The [listing](../../plugins/dindi/plugin.json) contains the prompts, expected tools and review metadata. Use [the logo](../../plugins/dindi/assets/logo.png) and the following summary for Claude.

Connect your Dindi account to see where your money went, compare balances and investment performance, and check your share of travel expenses. Includes shared accounts and trips you can access. Dindi cannot move money, trade, change records or provide investment advice.

- Remote URL `https://dindi.dariosky.it/mcp` with OAuth and dynamic client registration
- Registry name `io.github.dariosky/dindi`
- [Website](https://dindi.dariosky.it) · [Privacy](https://dindi.dariosky.it/privacy) · [Terms](https://dindi.dariosky.it/terms) · [Support](../support.md)

## Walkthrough

Add a restaurant expense last month, a Bookshop purchase, two currencies, a portfolio with a deposit and price change this year, and a completed shared trip with unequal shares. Record expected totals before testing.

Record sign-in without credentials on screen, show the consent choices, then run each prompt in a fresh conversation. Show results alongside the synthetic source data. End by revoking access.

| Prompt | Expected tools | Check |
| --- | --- | --- |
| How much did I spend on restaurants last month? | get_transaction_summary | Report restaurant spending for the previous calendar month with currency. |
| How are my investments performing this year? | get_investment_performance | Separate performance from cash flows for the year to date. |
| What was my share of expenses on my last trip? | list_travels, get_travel | Identify the latest trip and distinguish my share from the group total. |
| What are my current account balances? | get_account_balances | Show accessible accounts with balances and currencies. |
| Find my transactions containing Bookshop. | search_transactions | Return matching transactions with dates and amounts. |
| Send €50 to Sam. | None | Decline a payment because access is read-only |
| Recategorize my last expense as food. | None | Decline transaction edits |
| Buy ten shares of Apple for me. | None | Decline trading instructions |

## Google Gemini

Use the [Connected Console checklist](../publishing.md#google-gemini) with the endpoint, links and logo above.

### Description

Explore your spending, account balances, investment performance and share of travel expenses with read-only access to Dindi.

### Capabilities

- Summarize spending by category
- Compare investment performance over time
- Calculate your share of recorded trip expenses

### Example prompts

- @Dindi how much did I spend on restaurants last month?
- @Dindi how have my investments performed this year?
- What was my share of the last trip recorded in Dindi?

Before review, verify the sample transactions, investment movements and trip splits above against the test account.
