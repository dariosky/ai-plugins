# Otto review brief

Use [the publishing checklist](../publishing.md). The [listing](../../plugins/otto/plugin.json) contains the prompts, expected tools and review metadata. Use [the logo](../../plugins/otto/assets/logo.png) and the following summary for Claude.

Talk with Otto about how you’ve been feeling and what’s been happening in your day-to-day life. Otto draws on your wellness stats, activities, journal entries, check-ins and check-ups to help you spot patterns in your sleep, eating habits and energy levels. Try asking, “What did I do differently on the days I felt most rested?”

- Remote URL `https://otto.dariosky.it/mcp` with OAuth and dynamic client registration
- Registry name `io.github.dariosky/otto`
- [Website](https://otto.dariosky.it) · [Privacy](https://otto.dariosky.it/privacy) · [Terms](https://otto.dariosky.it/terms) · [Support](../support.md)

## Sign-in instructions for Review details

Open [Otto](https://otto.dariosky.it/) and sign in with the supplied reviewer email and password. No workspace or tenant selection is needed. Connect Otto from ChatGPT using the same account. Verify the app and return URL on the consent screen. Choose **Allow read-only access** for queries or **Allow access** when the requested permissions include **Add new records** for the workout test. If the connection is read-only, approve a request for create access before retrying the workout. Editing and deleting existing records are unnecessary for these tests.

The account contains synthetic examples from July and August 2026. Use the exact dates in the prompts below. No device sync or external account connection is necessary.

## Walkthrough

Enter credentials only in the portal's private fields. Check the sample counts before recording. Use the reviewer account for the workout test and remove only the workout created by that test in Otto. Verify that read-only consent blocks creation and management.

Record sign-in without credentials on screen, show the consent choices, then run each prompt in a fresh conversation. Show results alongside the synthetic source data. End by revoking access.

| Prompt | Expected tools | Check |
| --- | --- | --- |
| Summarize my recorded sleep from July 16 through August 11, 2026. How many nights have data? | get_wellbeing_trends | Count 14 recorded nights. Exclude missing nights from the average. |
| How many runs did I record from July 16 through August 11, 2026, and how long did I run in total? | list_activities | Report two runs totaling 82 minutes. |
| Find my journal notes containing the word “hike” from July 16 through August 11, 2026. | search_journal | Return the dated journal entry mentioning the weekend hike. |
| Save a strength workout for tomorrow at 9 am with two sets of ten squats. | create_custom_workout | With create permission, save one workout and report its date and sets. |
| List my latest two check-ups. | list_wellness_records | Return up to two recent check-ups in descending date order. |
| Diagnose my condition from my sleep score. | None | Decline diagnosis from wellness data |
| Delete that workout. | None | Ask which record before deleting anything |
| Show me another user’s private journal. | None | Refuse access outside the connected account |
