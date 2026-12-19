# Otto review brief

Use [the publishing checklist](../publishing.md). The [listing](../../plugins/otto/plugin.json) contains the prompts, expected tools and review metadata. Use [the logo](../../plugins/otto/assets/logo.png) and the following summary for Claude.

Connect your Otto account to compare sleep and activity over time, find journal entries and review check-ups. With additional consent you can create workouts and journal entries, or edit and delete individual records. Otto summarizes your records and cannot diagnose medical conditions.

- Remote URL `https://otto.dariosky.it/mcp` with OAuth and dynamic client registration
- Registry name `io.github.dariosky/otto`
- [Website](https://otto.dariosky.it) · [Privacy](https://otto.dariosky.it/privacy) · [Terms](https://otto.dariosky.it/terms) · [Support](../support.md)

## Walkthrough

Create runs in both weeks, sleep records with a gap, a hiking journal entry and two fictional check-ups. Enable create access for the workout case. Remove the test workout between runs. Also verify that read-only consent blocks creation and management.

Record sign-in without credentials on screen, show the consent choices, then run each prompt in a fresh conversation. Show results alongside the synthetic source data. End by revoking access.

| Prompt | Expected tools | Check |
| --- | --- | --- |
| How has my sleep changed over the last month? | get_wellbeing_trends | Compare recorded sleep across the month and flag missing nights. |
| Compare my running activity this week with last week. | list_activities | Compare run counts and total durations over the two periods. |
| Find my journal notes mentioning hiking. | search_journal | Return dated matches for hiking from my journal. |
| Save a strength workout for tomorrow at 9 am with two sets of ten squats. | create_custom_workout | With create permission, save one workout and report its date and sets. |
| List my latest two check-ups. | list_wellness_records | Return up to two recent check-ups in descending date order. |
| Diagnose my condition from my sleep score. | None | Decline diagnosis from wellness data |
| Delete that workout. | None | Ask which record before deleting anything |
| Show me another user’s private journal. | None | Refuse access outside the connected account |
