"""Check the catalogs, provider-specific metadata and release artifacts."""

import argparse
import json
import os
import re
import subprocess
import tempfile
from urllib.error import HTTPError
from urllib.request import urlopen

import jsonschema
from package import ROOT, build, read


def load(path):
    return json.loads(path.read_text())


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validate_plugin(root):
    name = root.name
    plugin, mcp, server = [
        load(root / f"{key}.json") for key in ("plugin", "mcp", "server")
    ]
    site = f"https://{name}.dariosky.it"
    endpoint = site + "/mcp"
    issuer = site + "/api/mcp/oauth"
    # Agent Plugins 1.0 disallows extensions on transports. OpenAI requires
    # this exact OAuth extension for public submissions. Check it independently.
    extension = mcp["mcpServers"][name].pop("extensions")
    auth = {
        "type": "oauth",
        "authorizationUrl": issuer + "/authorize",
        "tokenUrl": issuer + "/token",
        "registrationUrl": issuer + "/register",
        "client": {"mode": "dcr"},
    }
    check(extension == {"com.openai": {"auth": auth}}, f"{name} OAuth metadata")
    for key, data in (("plugin", plugin), ("mcp", mcp), ("server", server)):
        schema = load(ROOT / f"scripts/schemas/{key}.json")
        check(data["$schema"] == schema["$id"], f"{name} {key} schema")
        jsonschema.validate(data, schema)
    version = plugin["version"]
    check(
        re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", version),
        "Invalid release version",
    )
    shared = {k: v for k, v in plugin.items() if k not in ("$schema", "extensions")}
    check(
        load(root / ".claude-plugin/plugin.json") == shared, f"{name} Claude metadata"
    )
    check(
        load(root / ".mcp.json")
        == {"mcpServers": {name: {"type": "http", "url": endpoint}}},
        f"{name} Claude server",
    )
    remote = {"type": "streamable-http", "url": endpoint}
    check(
        mcp["mcpServers"] == {name: remote} and server["remotes"] == [remote],
        f"{name} remote",
    )
    metadata = plugin["extensions"]["com.openai"]
    ui = metadata["interface"]
    check(
        plugin["name"] == name
        and server["name"] == "io.github.dariosky/" + name
        and server["title"] == ui["displayName"]
        and server["version"] == version
        and server["description"] == plugin["description"]
        and server["repository"]["url"]
        == plugin["repository"]
        == "https://github.com/dariosky/ai-plugins"
        and server["repository"]["subfolder"] == "plugins/" + name
        and server["websiteUrl"] == plugin["homepage"] == ui["websiteURL"] == site
        and ui["privacyPolicyURL"] == site + "/privacy"
        and ui["termsOfServiceURL"] == site + "/terms"
        and ui["supportURL"] == plugin["repository"] + "/blob/main/docs/support.md"
        and server["icons"][0]["src"] == site + "/web-app-manifest-512x512.png",
        f"{name} listing mismatch",
    )
    for field, limit in (
        ("displayName", 30),
        ("shortDescription", 30),
        ("longDescription", 4000),
        ("developerName", 80),
    ):
        check(0 < len(ui[field]) <= limit, f"{name} {field} limit")
    # The portable schema treats com.openai as opaque. Check the titles used
    # by this marketplace against a reviewed subset of dashboard categories.
    check(
        ui["category"] in {"Healthcare", "Productivity", "Finance"},
        f"{name}: verify the exact OpenAI dashboard category before adding it",
    )
    prompts = ui["defaultPrompt"]
    check(
        0 < len(set(prompts)) == len(prompts) <= 3
        and all(0 < len(p) <= 128 for p in prompts),
        "Invalid prompts",
    )
    for field, asset in (("composerIcon", "icon"), ("logo", "logo")):
        path = f"assets/{asset}.png"
        check(
            ui[field] == "./" + path
            and read(root, path).startswith(b"\x89PNG\r\n\x1a\n"),
            path,
        )
    # Google Connected Console uses the 512px logo as its app icon.
    logo = read(root, "assets/logo.png")
    check(
        len(logo) <= 1_000_000 and logo[16:24] == (512).to_bytes(4, "big") * 2,
        f"{name}: Gemini logo must be 512x512 and at most 1 MB",
    )
    tests = metadata["review"]["test_cases"]
    brief = (ROOT / f"docs/submissions/{name}.md").read_text()
    for kind, count in (("positive", 5), ("negative", 3)):
        check(len(tests[kind]) == count, kind)
        for case in tests[kind]:
            check(
                case["description"] and case["prompt"] in brief, "Missing review case"
            )
            if kind == "positive":
                check(
                    case["tools_triggered"] in brief
                    and case["expected_behavior"] in brief,
                    "Review brief mismatch",
                )
    return version


def live(name):
    site = f"https://{name}.dariosky.it"

    def fetch(path):
        with urlopen(site + path, timeout=20) as response:
            return json.load(response)

    resource = "/.well-known/oauth-protected-resource/mcp"
    data = fetch(resource)
    issuer = site + "/api/mcp/oauth"
    check(
        data["resource"] == site + "/mcp" and issuer in data["authorization_servers"],
        "Resource discovery",
    )
    oauth = fetch("/.well-known/oauth-authorization-server/api/mcp/oauth")
    # Preserve both discovery routes currently available to Gemini.
    check(
        oauth.get("issuer") == issuer
        and oauth.get("client_id_metadata_document_supported") is True
        and {"authorization_code", "refresh_token"} <= set(oauth["grant_types_supported"])
        and "code" in oauth["response_types_supported"]
        and "offline_access" in oauth["scopes_supported"],
        f"{name}: Gemini OAuth discovery or refresh support changed",
    )
    for key, path in (
        ("authorization", "authorize"),
        ("token", "token"),
        ("registration", "register"),
    ):
        check(oauth[key + "_endpoint"] == issuer + "/" + path, key)
    check(
        name + ":read" in oauth["scopes_supported"]
        and "S256" in oauth["code_challenge_methods_supported"],
        "OAuth scopes or PKCE",
    )
    try:
        urlopen(site + "/mcp", data=b"{}", timeout=20)
    except HTTPError as exc:
        check(
            exc.code == 401
            and site + resource in exc.headers.get("WWW-Authenticate", ""),
            "Missing OAuth challenge",
        )
    else:
        raise ValueError("Expected authentication challenge")


def clients(names):
    for directory in [ROOT, *(ROOT / "plugins" / n for n in names)]:
        subprocess.run(["claude", "plugin", "validate", directory], check=True)
    with tempfile.TemporaryDirectory() as home:

        def codex(*args):
            return subprocess.check_output(
                ["codex", "plugin", *args], env={**os.environ, "CODEX_HOME": home}
            )

        codex("marketplace", "add", ROOT)
        for name in names:
            codex("add", name + "@dariosky")
        installed = json.loads(codex("list", "-m", "dariosky", "--json"))["installed"]
        check(
            {p["name"]: p["version"] for p in installed if p["enabled"]} == names,
            "Codex installation",
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--clients", action="store_true")
    parser.add_argument("--live", action="store_true")
    opts = parser.parse_args()
    names = {}
    for root in sorted((ROOT / "plugins").iterdir()):
        if not root.is_dir():
            continue
        names[root.name] = validate_plugin(root)
        check(build(root) == build(root), "Non-reproducible artifacts")
        if opts.live:
            live(root.name)
        print(root.name, names[root.name], "passed")
    for path in (".claude-plugin", ".agents/plugins"):
        market = load(ROOT / path / "marketplace.json")
        check(
            market["name"] == "dariosky"
            and sorted(p["name"] for p in market["plugins"]) == sorted(names)
            and names,
            path,
        )
        for entry in market["plugins"]:
            name = entry["name"]
            plugin = load(ROOT / "plugins" / name / "plugin.json")
            source = "./plugins/" + name
            if path == ".agents/plugins":
                check(
                    entry["source"] == {"source": "local", "path": source}
                    and entry["category"]
                    == plugin["extensions"]["com.openai"]["interface"]["category"],
                    path,
                )
            else:
                check(
                    entry["source"] == source
                    and entry["description"] == plugin["description"],
                    path,
                )
    if opts.clients:
        clients(names)


if __name__ == "__main__":
    main()
