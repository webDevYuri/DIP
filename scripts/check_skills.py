"""Check DIP's shared instructions, standalone references and documentation."""

import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
UI = ("create", "redesign", "polish")
SPECIALISTS = (*UI, "api-master", "endpoint-audit")
NAMES = (*SPECIALISTS, "orchestrate", "setup")
FLAGS = ("automatic_skill_selection", "automatic_orchestration")
WEB = "WEB_DESIGN_PLAYBOOK.md"
AUDIT = "SECURITY_AUDIT_PLAYBOOK.md"
ROUTES = {
    WEB: "CORE MAP BRIEF LOOK TRAVEL TRADE SERVICE MEDIA ART PAGE TYPE SYSTEM "
    "CONTROL FORM NAV FIND METRICS STATE SIGNAL MOTION STORY ACCESS BUILD CHECK CRITIQUE",
    "BP.md": "CORE MAP DESIGN API DATA COST OPS",
    AUDIT: "CORE MAP TRACE THREAT M01 M02 M03 M04 M05 M06 M07 M08 M09 F VERIFY IMPACT REPORT CHECK",
}
MANDATORY_AUDIT = "CORE MAP TRACE THREAT M02 VERIFY IMPACT REPORT CHECK".split()


def require(value, message):
    if not value:
        raise SystemExit(f"FAIL  {message}")


def read(path):
    return path.read_text(encoding="utf-8")


def managed_block(text):
    start, end = "<!-- DIP:START -->", "<!-- DIP:END -->"
    lines = text.splitlines()
    require(lines.count(start) == lines.count(end) == 1, "Expected one DIP block")
    require(lines.index(start) < lines.index(end), "Reversed DIP markers")
    return lines[lines.index(start) + 1 : lines.index(end)]


def check_documentation(readme):
    template = managed_block(read(SKILLS / "setup/SKILL.md"))
    rows = [line.split()[1] for line in template if " — " in line and line.startswith("- ")]
    require(rows == list(NAMES[:-1]), "Setup must list the six engineering skills in order")
    for key in FLAGS:
        entries = [line for line in template if line.startswith(f"- {key}:")]
        require(entries == [f"- {key}: true"], f"Invalid setup template for {key}")
    example = [
        line.replace("automatic_orchestration: true", "automatic_orchestration: false")
        for line in template
        if not line.startswith(("- redesign ", "- polish ", "- endpoint-audit ", "- orchestrate "))
    ]
    require(managed_block(readme) == example, "README example differs from setup")
    matrix = re.findall(r"^\| `(true|false)` \| `(true|false)` \|", readme, re.M)
    expected = [(a, b) for a in ("false", "true") for b in ("false", "true")]
    require(sorted(matrix) == expected, "README must cover each flag combination once")
    for block in re.findall(r"(?s)```sh\n(.*?)\n```", readme):
        require("skills update" not in block or "skills remove" not in block, "Separate update and removal")


def check_playbook(path):
    text = read(path)
    parts = re.split(r"^## (\w+).*?$", text, flags=re.M)
    sections = dict(zip(parts[1::2], parts[2::2]))
    expected = ROUTES[path.name].split()
    require(sorted(parts[1::2]) == sorted(expected), f"Check missing or duplicate headings in {path}")
    require(all(body.strip() for body in sections.values()), f"Empty section in {path}")
    routing = sections["MAP"]
    required = expected[2:]
    if path.name == AUDIT:
        required = expected
        mandatory = set(re.findall(r"\b[A-Z0-9]+\b", routing.split(".", 1)[0]))
        require(mandatory.issuperset(MANDATORY_AUDIT), "Missing mandatory audit reading")
    for section in required:
        require(re.search(rf"\b{section}\b", routing), f"{path.name} MAP misses {section}")
    if path.name == AUDIT:
        rows = re.findall(r"^(\d+)\. ", sections["REPORT"], re.M)
        require(rows == list("1234567"), "Audit report shape changed")
        require("Passive review only" in sections["CORE"], "Audit scope changed")
    return path.stat().st_size


def check_skill(name, readme):
    folder = SKILLS / name
    instruction = folder / "SKILL.md"
    text = read(instruction)
    require(f"(skills/{name}/SKILL.md)" in readme, f"README missing {name}")
    metadata = text.split("---\n", 2)
    require(len(metadata) == 3 and not metadata[0], f"Malformed frontmatter in {name}")
    fields = metadata[1].splitlines()
    require(f"name: {name}" in fields, f"Name mismatch in {name}")
    require(any(row.startswith("description: ") for row in fields), f"Missing description in {name}")
    require('opencode/autoinvoke: "false"' in metadata[1], f"OpenCode setting in {name}")
    policy = read(folder / "agents/openai.yaml")
    implicit = "false" if name == "setup" else "true"
    settings = re.findall(r"^ +allow_implicit_invocation: (.*)$", policy, re.M)
    require(settings == [implicit], f"Codex policy in {name}")
    paragraphs = metadata[2].strip().split("\n\n")
    require(len(paragraphs) >= 2, f"Missing instructions in {name}")
    gate = paragraphs[1]
    if name == "setup":
        require("only on explicit invocation" in gate, "Setup must remain manual")
    else:
        flag = FLAGS[0] if name in SPECIALISTS else FLAGS[1]
        expected = f"single `{flag}` setting of literal `true`"
        require(expected in gate and "explicit invocation" in gate, f"Invocation gate in {name}")
    if name == "orchestrate":
        require(f"`{FLAGS[0]}`" in metadata[2], "Independent specialist selection missing")
    playbook = WEB if name in UI else {"api-master": "BP.md", "endpoint-audit": AUDIT}.get(name)
    refs = re.findall(r"\]\(([^)]+)\)", text)
    expected = [f"references/{playbook}"] if playbook else []
    if playbook in (WEB, AUDIT):
        expected.append(expected[0].replace("_PLAYBOOK", "_EVIDENCE"))
    require(sorted(refs) == sorted(expected), f"Standalone reference links in {name}")
    active = instruction.stat().st_size
    optional = 0
    for ref in refs:
        path = folder / ref
        local = path.resolve().is_relative_to(folder.resolve())
        require(local and path.is_file(), f"Invalid reference {ref}")
        if path.name in ROUTES:
            active += check_playbook(path)
        else:
            headings = re.findall(r"^## (\w+)", read(path), re.M)
            require(headings == ["BENCH", "SOURCES"], f"Appendix {ref}")
            optional += path.stat().st_size
    print(f"{name:16} {active:8,} active bytes   {optional:8,} optional bytes")
    return gate


def main():
    readme = read(ROOT / "README.md")
    require({p.name for p in SKILLS.iterdir() if p.is_dir()} == set(NAMES), "Unexpected skill inventory")
    check_documentation(readme)
    gates = {name: check_skill(name, readme) for name in NAMES}
    require(len({gates[name] for name in SPECIALISTS}) == 1, "Specialist activation rules differ")
    for filename in (WEB, WEB.replace("_PLAYBOOK", "_EVIDENCE")):
        copies = [SKILLS / name / "references" / filename for name in UI]
        digests = {hashlib.sha256(path.read_bytes()).digest() for path in copies}
        require(len(digests) == 1, f"UI copies differ for {filename}")
    print("DIP consistency checks passed. Sizes include full files, independent of selective reads.")


if __name__ == "__main__":
    main()
