#!/usr/bin/env python3
"""Build the agent-directory submission packages from plugins/char.

  python3 -I submissions/build.py          rebuild both packages
  python3 -I submissions/build.py --check  fail if either is stale

plugins/char mirrors fastrepl/char's shared/agent-plugins/char. The OpenAI
ZIP takes the skill and icon from there and its manifests from
submissions/openai; the Hermes package copies the skill next to its own
plugin.json. The test-case tables in submissions/openai/test-cases.md are
rendered from submissions/openai/plugin.json.
"""

import json
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "plugins" / "char"
OPENAI = ROOT / "submissions" / "openai"
HERMES = ROOT / "submissions" / "hermes" / "char"
CASES = OPENAI / "test-cases.md"
CASES_START = "<!-- cases:start -->"
CASES_END = "<!-- cases:end -->"
ZIP_DATE = (1980, 1, 1, 0, 0, 0)


def fail(message):
    sys.exit(f"error: {message}")


def files_under(base):
    return sorted(p for p in base.rglob("*") if p.is_file() and p.name != ".DS_Store")


def openai_entries():
    entries = {
        "plugin.json": (OPENAI / "plugin.json").read_bytes(),
        "mcp.json": (OPENAI / "mcp.json").read_bytes(),
        "assets/icon.png": (SOURCE / "assets" / "icon.png").read_bytes(),
    }
    for path in files_under(SOURCE / "skills"):
        entries[path.relative_to(SOURCE).as_posix()] = path.read_bytes()
    return dict(sorted(entries.items()))


def check_openai_manifest():
    manifest = json.loads((OPENAI / "plugin.json").read_text())
    openai = manifest["extensions"]["com.openai"]
    ui = openai["interface"]
    limits = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}
    for field, limit in limits.items():
        if not ui.get(field) or len(ui[field]) > limit:
            fail(f"interface.{field} must be 1-{limit} characters")
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if not ui.get(field, "").startswith("https://"):
            fail(f"interface.{field} must be an https URL")
    prompts = ui.get("defaultPrompt", [])
    if len(prompts) > 3 or any(len(p) > 128 for p in prompts):
        fail("defaultPrompt takes at most 3 prompts of at most 128 characters")
    if len(ui.get("capabilities", [])) > 20 or any(len(c) > 120 for c in ui["capabilities"]):
        fail("capabilities takes at most 20 labels of at most 120 characters")
    cases = openai["review"]["test_cases"]
    if len(cases["positive"]) != 5 or len(cases["negative"]) != 3:
        fail("initial MCP review needs exactly 5 positive and 3 negative test cases")
    for case in cases["positive"]:
        for field in ("description", "prompt", "tools_triggered", "expected_behavior"):
            if not case.get(field):
                fail(f"positive case is missing {field}")
    servers = json.loads((OPENAI / "mcp.json").read_text())["mcpServers"]
    if len(servers) != 1:
        fail("mcp.json must declare exactly one server")
    server = next(iter(servers.values()))
    source_url = json.loads((SOURCE / "mcp.json").read_text())["mcpServers"]["char"]["url"]
    if server["url"] != source_url:
        fail(f"mcp.json url {server['url']} differs from plugins/char ({source_url})")
    return manifest["version"]


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def rendered_cases():
    cases = json.loads((OPENAI / "plugin.json").read_text())["extensions"]["com.openai"]["review"]["test_cases"]
    lines = [
        "## Positive cases",
        "",
        "| # | Case | Prompt | Tools | Expected behavior |",
        "| - | ---- | ------ | ----- | ----------------- |",
    ]
    for index, case in enumerate(cases["positive"], 1):
        lines.append(
            f"| {index} | {cell(case['description'])} | {cell(case['prompt'])} | "
            f"{cell(case['tools_triggered'])} | {cell(case['expected_behavior'])} |"
        )
    lines += ["", "## Negative cases", "", "| # | Prompt | Expected behavior |", "| - | ------ | ----------------- |"]
    for index, case in enumerate(cases["negative"], 1):
        lines.append(f"| {index} | {cell(case['prompt'])} | {cell(case['description'])} |")
    text = CASES.read_text()
    head, rest = text.split(CASES_START, 1)
    _, tail = rest.split(CASES_END, 1)
    return f"{head}{CASES_START}\n" + "\n".join(lines) + f"\n{CASES_END}{tail}"


def build_zip(entries, target):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in entries.items():
            info = zipfile.ZipInfo(name, ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)


def zip_contents(path):
    with zipfile.ZipFile(path) as archive:
        return {name: archive.read(name) for name in sorted(archive.namelist())}


def hermes_stale():
    expected = {p.relative_to(SOURCE / "skills").as_posix(): p.read_bytes() for p in files_under(SOURCE / "skills")}
    actual = {p.relative_to(HERMES / "skills").as_posix(): p.read_bytes() for p in files_under(HERMES / "skills")} if (HERMES / "skills").exists() else {}
    return expected != actual


def main():
    check = "--check" in sys.argv[1:]
    version = check_openai_manifest()
    zip_path = OPENAI / f"char-openai-{version}.zip"
    entries = openai_entries()
    stale = []
    if check:
        if not zip_path.exists() or zip_contents(zip_path) != entries:
            stale.append(zip_path.relative_to(ROOT).as_posix())
        if hermes_stale():
            stale.append((HERMES / "skills").relative_to(ROOT).as_posix())
        if CASES.read_text() != rendered_cases():
            stale.append(CASES.relative_to(ROOT).as_posix())
        if stale:
            fail("stale, run python3 -I submissions/build.py: " + ", ".join(stale))
        print("submissions are up to date with plugins/char")
        return
    for old in OPENAI.glob("char-openai-*.zip"):
        old.unlink()
    with tempfile.TemporaryDirectory() as tmp:
        built = Path(tmp) / zip_path.name
        build_zip(entries, built)
        shutil.copyfile(built, zip_path)
    shutil.rmtree(HERMES / "skills", ignore_errors=True)
    shutil.copytree(SOURCE / "skills", HERMES / "skills")
    CASES.write_text(rendered_cases())
    print(f"wrote {zip_path.relative_to(ROOT)} ({len(entries)} files) and {(HERMES / 'skills').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
