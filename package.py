"""Build dist/power-of-7.zip: one file with all the skills, uploaded to Claude once.

    python package.py                     uses the template team.md
    python package.py path/to/team.md     uses your team's settings

dist/one-by-one/ has the same skills as separate files, for accounts that cannot upload a plugin,
and for giving a candidate the discovery skill alone.
"""
import json
import pathlib
import re
import sys
import zipfile

root = pathlib.Path(__file__).resolve().parent
team = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "team.md"
if not team.is_file():
    sys.exit(f"Team settings not found: {team}")
settings = team.read_text(encoding="utf-8-sig")
blanks = re.findall(r"\[[^\]]+\]", (root / "team.md").read_text(encoding="utf-8"))
left = sum(blank in settings for blank in blanks)
if left:
    print(f"Note: {left} field(s) in {team.name} are not filled in. The skills will ask for what they need.")
# Candidates only need to know whether there is a shared space, not where it is or how the team works.
for_candidates = re.sub(r"(?mi)^.*\*\*Location.*\n?", "", settings)
for_candidates = re.sub(r"(?msi)^## *(How we work|كيف نعمل).*?(?=^## |\Z)", "", for_candidates)
version = (root / "VERSION").read_text(encoding="utf-8").strip()
settings, for_candidates = (f"{text.rstrip()}\n\n**Skills version:** {version}\n" for text in (settings, for_candidates))

# One copy of the first-run explanation, the sharing rules, the record formats, the decision method, the advice on
# people and the team page. Every member skill gets all of them, so any of them can start a team and refresh the page.
shared = {f"references/{name}": root / "skills/power-of-7-member/references" / name
          for name in ("start.md", "sharing.md", "protocol.md", "decisions.md", "people.md")}
shared.update({name: root / "skills/power-of-7-map" / name for name in ("references/data.md", "assets/team-map.html")})

dist = root / "dist"
single = dist / "one-by-one"
single.mkdir(parents=True, exist_ok=True)
for old in [*dist.glob("*.skill"), *single.glob("*.skill")]:
    old.unlink()

plugin = {
    "name": "power-of-7",  # Claude's permanent name for it: a new version must keep it
    "version": f"{version}.0",
    "description": "Helps a small team take one real problem to one paying customer in 30 days, in Arabic and English.",
    "author": {"name": "Power of 7"},
    "license": "MIT",
}


def files_of(skill):
    """Every file of one skill, as (path inside the skill, content)."""
    for f in sorted(skill.rglob("*")):
        name = f.relative_to(skill)
        hidden = any(part.startswith((".", "__")) for part in name.parts)
        if f.is_file() and not hidden and name.as_posix() != "references/team.md":
            yield name.as_posix(), f.read_bytes()
    discovery = skill.name == "power-of-7-discovery"
    yield "references/team.md", (for_candidates if discovery else settings).encode("utf-8")
    if not discovery:
        for name, f in shared.items():
            if not (skill / name).is_file():
                yield name, f.read_bytes()


with zipfile.ZipFile(dist / "power-of-7.zip", "w", zipfile.ZIP_DEFLATED) as everything:
    everything.writestr("power-of-7/.claude-plugin/plugin.json", json.dumps(plugin, indent=2))
    everything.write(root / "LICENSE", "power-of-7/LICENSE")
    for skill in sorted(p.parent for p in (root / "skills").glob("*/SKILL.md")):
        with zipfile.ZipFile(single / f"{skill.name}.skill", "w", zipfile.ZIP_DEFLATED) as z:
            for name, content in files_of(skill):
                z.writestr(f"{skill.name}/{name}", content)
                everything.writestr(f"power-of-7/skills/{skill.name}/{name}", content)
        print("added", skill.name)
print("Upload this one file to Claude:", (dist / "power-of-7.zip").relative_to(root))
