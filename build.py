# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "template"
INCLUDE = re.compile(r"\{\{>\s*([a-z0-9-]+)\s*\}\}")
VAR = re.compile(r"\[\[([a-z_]+)\]\]")
CONFIG_NAME = re.compile(r"`(?:\$)?([A-Z][A-Z0-9_]{3,})`")
STEP_DEFAULTS = {
    "on_failure": "fail",
    "skip_policy": "never",
    "max_retries": 0,
    "allow_non_interactive": True,
    "bmad_enabled": False,
}
NOT_CONFIG = {"AGENTS", "CLAUDE", "README", "BLOCKING", "CLEAN", "ACCEPTED", "REJECTED", "BLOCKED", "IMPLEMENTED",
              "PARTLY", "NOT", "COVERED", "RED", "YELLOW", "GREEN", "REGRESSION", "HEADLINE", "CONFLICTING", "DIRTY",
              "MERGED", "LANDED", "ROUTED", "DESIGN", "PASS", "FAIL", "STAGING_PUSH_TOKEN", "FLOW_WEBHOOK_URL",
              "FLOW_WEBHOOK_TOKEN", "UAT_", "REPO", "CHECKOUT", "ROLE"}


class Literal(str):
    pass


def literal_representer(dumper, value):
    return dumper.represent_scalar("tag:yaml.org,2002:str", value, style="|")


def str_representer(dumper, value):
    if "\n" in value:
        return literal_representer(dumper, value)
    return dumper.represent_scalar("tag:yaml.org,2002:str", value)


class Dumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


Dumper.add_representer(Literal, literal_representer)
Dumper.add_representer(str, str_representer)


def fail(message):
    sys.exit(f"build: {message}")


def read_fragment(name):
    for folder in ("shared", "prompts"):
        path = TEMPLATE / folder / f"{name}.md"
        if path.exists():
            return path.read_text()
    fail(f"include not found: {name}")


def render(text, variables, seen=()):
    def include(match):
        name = match.group(1)
        if name in seen:
            fail(f"include cycle through {name}")
        return render(read_fragment(name), variables, (*seen, name))

    text = INCLUDE.sub(include, text)
    text = VAR.sub(lambda m: variables[m.group(1)] if m.group(1) in variables else fail(f"unset [[{m.group(1)}]]"), text)
    return "\n".join(line.rstrip() for line in text.strip().splitlines())


def expand(names, sets):
    result = []
    for name in names:
        for item in sets.get(name, [name]):
            if item not in result:
                result.append(item)
    return result


def build():
    manifest = yaml.safe_load((TEMPLATE / "manifest.yaml").read_text())
    sets = manifest.pop("x_config_sets")
    out_dir = ROOT / "dist" / manifest["namespace"] / manifest["slug"]
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    tool_keys = [tool["key"] for tool in manifest["tools"]]
    agents = {agent["key"] for agent in manifest["agents"]}
    mcp = {server["key"] for server in manifest["mcp_servers"]}
    columns = {column["key"] for column in manifest["board"]["columns"]}
    config_names = {v["name"] for v in manifest["variables"]} | {s["name"] for s in manifest["requires"]["secrets"]}

    for asset in manifest["assets"]:
        source = ROOT / asset.pop("source")
        target = out_dir / asset["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    asset_keys = {asset["key"] for asset in manifest["assets"]}

    unknown_config = set()
    for workflow in manifest["workflows"]:
        workflow["base"] = {
            "tools": tool_keys,
            "repositories": ["app"],
            "config_items": sets["common"],
        }
        step_keys = {step["key"] for step in workflow["steps"]}
        for step in workflow["steps"]:
            text = render((TEMPLATE / "prompts" / step.pop("file")).read_text(), step.pop("vars", {}))
            if len(text) > 65536:
                fail(f"{workflow['key']}/{step['key']}: instructions too long ({len(text)})")
            unknown_config |= {n for n in CONFIG_NAME.findall(text) if n not in config_names and n not in NOT_CONFIG}
            ordered = {"key": step.pop("key"), "name": step.pop("name"), "agent": step.pop("agent"),
                       "instructions": Literal(text)}
            if step.get("agent") and step["agent"] not in agents:
                fail(f"unknown agent {step['agent']}")
            if ordered["agent"] not in agents:
                fail(f"unknown agent {ordered['agent']}")
            for server in step.get("mcp_servers", []):
                if server not in mcp:
                    fail(f"unknown MCP server {server}")
            for key in step.get("assets", []):
                if key not in asset_keys:
                    fail(f"unknown asset {key}")
            for dependency in step.get("depends_on", []):
                if dependency not in step_keys:
                    fail(f"{workflow['key']}/{ordered['key']}: unknown dependency {dependency}")
            if "config_items" in step:
                step["config_items"] = expand(step["config_items"], sets)
                for name in step["config_items"]:
                    if name not in config_names:
                        fail(f"unknown config item {name}")
            for sub in step.get("sub_steps", []):
                if set(sub) - {"name", "instructions", "required"}:
                    fail(f"{workflow['key']}/{ordered['key']}: malformed sub-step {sub}")
                sub.setdefault("required", True)
            ordered.update(step)
            for key, value in STEP_DEFAULTS.items():
                ordered.setdefault(key, value)
            if ordered["bmad_enabled"] and "bmad" not in text.lower():
                fail(f"{workflow['key']}/{ordered['key']}: BMAD is enabled but the instructions never use it")
            step.clear()
            step.update(ordered)

    workflows = {workflow["key"] for workflow in manifest["workflows"]}
    for trigger in manifest["triggers"]:
        if trigger["workflow"] not in workflows:
            fail(f"trigger for unknown workflow {trigger['workflow']}")
        for field in ("column", "subject_column"):
            if field in trigger and trigger[field] not in columns:
                fail(f"trigger for unknown column {trigger[field]}")
    for variable in manifest["variables"]:
        if len(variable.get("description", "")) > 1000:
            fail(f"variable {variable['name']}: description over 1000 characters")

    (out_dir / "template.yaml").write_text(
        yaml.dump(manifest, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=10_000, default_flow_style=False)
    )
    for name in ("README.md", "SETUP.md"):
        shutil.copyfile(ROOT / "catalog" / name, out_dir / name)

    if unknown_config:
        print("build: names in backticks that are no config item:", ", ".join(sorted(unknown_config)))
    print(f"build: wrote {out_dir.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
