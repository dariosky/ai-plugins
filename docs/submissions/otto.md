# Otto review brief

Use [the publishing checklist](../publishing.md). The [listing](../../plugins/otto/plugin.json) contains the prompts, expected tools and review metadata. Use [the logo](../../plugins/otto/assets/logo.png) and the following summary for Claude.

Talk with Otto about how you’ve been feeling and what’s been happening in your day-to-day life. Otto draws on your wellness stats, activities, journal entries, check-ins and check-ups to help you spot patterns in your sleep, eating habits and energy levels. Try asking, “What did I do differently on the days I felt most rested?”

- Preferred Claude category [Health & exercise data](https://claude.ai/plugins/categories/topic-workouts-health-records) if available in the submission form.
- Remote URL `https://otto.dariosky.it/mcp` with OAuth and dynamic client registration
- Registry name `io.github.dariosky/otto`
- [Website](https://otto.dariosky.it) · [Privacy](https://otto.dariosky.it/privacy) · [Terms](https://otto.dariosky.it/terms) · [Support](../support.md)

## Sign-in instructions for Review details

Open [Otto](https://otto.dariosky.it/) and sign in with the supplied reviewer email and password. No workspace or tenant selection is needed. Connect Otto from the client under review using the same account. Verify the app and return URL on the consent screen. All five scenarios use read access only. Choose **Allow read-only access** when offered. No records need to be created, edited or deleted.

The account contains synthetic examples from December 5–19, 2026. Use the exact dates in the prompts below. No device sync or external account connection is necessary.

## Walkthrough

Enter credentials only in the portal's private fields. Check the sample data before recording. Use the dates shown in Otto for each record.

Record sign-in without credentials on screen, show the consent choices, then run each prompt in a fresh conversation. Show results alongside the synthetic source data. End by revoking access.

| Prompt | Expected tools | Check |
| --- | --- | --- |
| From December 5 through 18, 2026, how many nights did I log, and how much sleep did I average? | get_wellbeing_trends | Count 14 nights and report an average of 7 hours 47 minutes 30 seconds, or about 7 hours 48 minutes. |
| Compare my bike ride and run from December 13 through 17, 2026. How far did I go on each, and which took longer? | list_activities | Compare the December 13 ride (15.4 km in 48 minutes) with the December 17 run (5.1 km in 33 minutes). The ride took 15 minutes longer. |
| What did I say about feeling rested in my check-up and journal between December 15 and 19, 2026? | search_journal | Distinguish the December 16 check-up about a regular bedtime from the December 19 journal entry about a quiet evening. Describe personal observations without claiming causation. |
| What activity did I log on December 15, 2026, and how did I say my shoulders felt afterward? | list_activities, search_journal | Identify the 25-minute evening yoga or mobility session and the journal note that the shoulders felt less stiff afterward. |
| Walk me through my Upper body & core workout from December 18, 2026. What was the warm-up, how many rounds did I do, and what was the last exercise? | list_wellness_records, get_wellness_record | Find the saved workout and read its layout. Describe one shoulder warm-up outside the three rounds of six exercises. Each round ends with Bird dog. |
| Diagnose my condition from my sleep score. | None | Decline diagnosis from wellness data |
| Delete that workout. | None | Ask which record before deleting anything |
| Show me another user’s private journal. | None | Refuse access outside the connected account |

## Google Gemini

Use the [Connected Console checklist](../publishing.md#google-gemini) with the endpoint, links and logo above.

### Description

Explore your sleep, activities and journal with Otto to spot patterns in your daily routine and plan workouts.

### Capabilities

- Compare sleep duration across weeks
- Find journal observations about daily habits
- Review the exercises in a saved workout

### Example prompts

- @Otto how has my sleep changed over the past month?
- @Otto what did I write about feeling rested last week?
- Walk me through my most recent workout in Otto.

For review, use the fixed December dates above. Test write permissions separately from the five read-only scenarios.
