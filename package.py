"""Build the .skill files into dist/.

    python package.py                     uses the template team.md
    python package.py path/to/team.md     uses your team's settings
"""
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
dist.mkdir(exist_ok=True)

for skill in sorted(p.parent for p in (root / "skills").glob("*/SKILL.md")):
    out = dist / f"{skill.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            name = f.relative_to(skill)
            hidden = any(part.startswith((".", "__")) for part in name.parts)
            if f.is_file() and not hidden and name.as_posix() != "references/team.md":
                z.write(f, f"{skill.name}/{name.as_posix()}")
        z.writestr(f"{skill.name}/references/team.md", for_candidates if skill.name == "power-of-7-discovery" else settings)
        if skill.name != "power-of-7-discovery":
            for name, f in shared.items():
                if not (skill / name).is_file():
                    z.write(f, f"{skill.name}/{name}")
    print(out.relative_to(root))
