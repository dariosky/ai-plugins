# Publishing a plugin

Each plugin has its own version and release tag. The GitHub workflow publishes files only. Directory submissions are separate.

## Check and release

Use Python 3.11+, jsonschema, Claude Code and Codex CLI. Run from the repository root in a virtual environment.

```sh
python -m pip install jsonschema==4.25.1
python scripts/validate.py --clients --live
python scripts/package.py otto-v1.0.0
(cd dist/otto-v1.0.0 && shasum -a 256 -c SHA256SUMS)
```

Replace the example tag with the intended plugin and version. Update both plugin manifests, server version, release notes, README download links and review brief together. After main passes validation, tag the exact reviewed commit and push that tag. Never move a published tag. Verify the Release plugin workflow, download all four assets and compare checksums. If publication succeeds but verification fails, check the existing assets before retrying.

Schema snapshots under `scripts/schemas` come from their respective `$id` URLs. The [portable MCP schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json) rejects extra transport fields. The [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission) requires the OAuth extension. Validation checks that extension separately and validates the remaining transport against the unmodified schema. Confirm acceptance in the portal before submitting.

## Review preparation

Use the [Otto](submissions/otto.md) or [Dindi](submissions/dindi.md) brief. Create a dedicated synthetic account per product that works without interactive email codes, MFA or private network access. Never put credentials or private review links in public files. Run all five positive and three negative scenarios, verify tool annotations and permission failures, and record a walkthrough using synthetic data only.

Check actual tool inputs, responses, consent, disclosures and retention against [OpenAI guidelines](https://developers.openai.com/apps-sdk/app-submission-guidelines/) and [Anthropic directory policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy). Review Otto journal and check-up text for protected health information and Dindi transaction descriptions for restricted payment data. Check free text for identifiers or secrets. Stop submission if restricted data can be processed or disclosures are inadequate. Resolve server changes separately. Verify product categories and regional availability in each portal.

## OpenAI

1. Choose the verified publisher identity in the [plugin portal](https://platform.openai.com/apps-manage). Upload the primary ZIP. Check the listing, support and privacy links, icons, category and OAuth DCR settings.
2. Arrange for each product host to serve the exact portal challenge token as plain text at `/.well-known/openai-apps-challenge`. Verify the challenge and connect the reviewer account. Inspect discovered tools and automated findings.
3. Enter credentials privately and supply the recording URL. Confirm imported review cases and release notes. Resolve findings before signing attestations and submitting. Publish after approval.

## Claude

The [directory submission portal requires a paid Claude plan](https://claude.com/resources/articles/build-plugins-for-claude) for both single connectors and GitHub bundles. For Otto, choose the single remote MCP connector route. On Claude Free, test with a custom connector before submission.

Submit each remote URL separately in the [Claude directory portal](https://claude.ai/directory/manage) using the matching brief and icon. Choose OAuth, check the callback and consent flow, provide private review access, resolve scan findings and review the listing before publication. Claude Code marketplace installation works independently.

## Google Gemini

[Apply for Connected Apps preview access](https://connected.google.com/console/help/?apply=) and check [account permissions and endpoint requirements](https://developers.google.com/connected-apps/gpc/prerequisites). Custom connections in Gemini do not register a public listing.

1. In [Connected Console](https://connected.google.com/), create separate connected apps for [Otto](submissions/otto.md#google-gemini) and [Dindi](submissions/dindi.md#google-gemini). Select **MCP server**. Check category requirements before creating each app. Category and connection type are permanent. Confirm launch regions with Google for the globally hosted .it URLs before selecting availability.
2. Use each brief’s copy, website, privacy and terms links, and 512 × 512 logo. Enter its HTTPS MCP endpoint. If challenged, serve Google's downloaded JSON at `/.well-known/google-connected-apps` on that host with a direct HTTPS 200 response. Verify in the console. Keep personal connector URLs and reviewer credentials out of Git.
3. Choose user-delegated OAuth (Authorization Code). Verify that the server permits the exact app-specific redirect URIs supplied by Google and choose automatic discovery. Google tries client ID metadata documents first and dynamic client registration second. Authenticate and sync with access to the intended tools. Review the snapshot, select Gemini and supported languages and regions, and leave unnecessary location context off. Require confirmation for all Otto writes. Keep Dindi read-only.
4. Add your own Google account as a tester. Provide Google’s reviewer with separate synthetic test accounts without 2FA and instructions via a private channel. Verify the fixtures first. Follow the [review and publication steps](https://developers.google.com/connected-apps/gpc/perform-the-steps) and [platform policy](https://developers.google.com/connected-apps/connected-apps-policy). Send each preview for review separately and publish after approval.

### Gemini regression checks

After OAuth or tool changes run `python3 scripts/validate.py --live` for both servers. This checks public discovery and the authentication challenge. In Gemini Developer Mode also test a fresh connection, tool discovery, the review prompts and a follow-up after token refresh. Verify Otto read-only consent blocks writes, then test creation with explicit consent on a disposable record. Verify Dindi declines transfers and edits. Revoke each grant in Connected apps and confirm another read requires authorization. Resync changed tools in the draft and retest before submitting an update.

## MCP Registry

Use the [official publisher](https://modelcontextprotocol.io/registry/quickstart) with the GitHub identity that controls `dariosky`. Compare the released server JSON with the checked-out tagged copy. Check for an existing version before publishing. Run these commands only when ready for public registration, changing the directory for Dindi.

```sh
cd plugins/otto
mcp-publisher login github
mcp-publisher publish
```

Look up the exact name and version in the [registry](https://registry.modelcontextprotocol.io/) and verify its remote URL. Update the marketplace README with confirmed directory links as they become available.
