# Add a plugin

1. Copy a plugin directory to `plugins/<name>`. Use a unique lowercase slug. Replace all product fields, prompts, tool names, URLs and artwork. Start at `1.0.0`.
2. Keep portable metadata in `plugin.json` and copy its shared fields into `.claude-plugin/plugin.json`. Use the OpenAI interface for presentation and review cases. Keep any credentials outside Git.
3. Configure the same HTTPS endpoint in `mcp.json`, Claude's `.mcp.json` and the registry's `server.json`. Check OAuth discovery against the live service. The current validator expects a Dariosky subdomain, the existing OAuth routes and a product read scope. For a different provider, adapt these checks and the packaging allowlist to its actual requirements.
4. Copy the exact category title from the OpenAI dashboard and add it to the reviewed set in `scripts/validate.py` if needed. Register the relative directory in both marketplace indexes. Add a README row, release links, product instructions and a matching review brief under `docs/submissions`.
5. Run the [release checks](publishing.md) and test with synthetic records before submission.
