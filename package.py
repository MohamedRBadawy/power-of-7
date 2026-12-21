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

# One copy of the sharing rules, record formats, decision method and advice on people, used by every member skill.
shared = [root / "skills/power-of-7-member/references" / name for name in ("protocol.md", "decisions.md", "people.md")]
uses_shared = {"power-of-7-project", "power-of-7-synthesis", "power-of-7-map"}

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
        if skill.name in uses_shared:
            for f in shared:
                z.write(f, f"{skill.name}/references/{f.name}")
    print(out.relative_to(root))
