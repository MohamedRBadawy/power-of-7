"""Build power-of-7-discovery.skill.

    python package.py                     uses the template team.md
    python package.py path/to/team.md     uses your team's settings
"""
import pathlib
import sys
import zipfile

root = pathlib.Path(__file__).resolve().parent / "skills"
skill = root / "power-of-7-discovery"
team = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else skill / "references" / "team.md"
out = pathlib.Path("dist") / "power-of-7-discovery.skill"
out.parent.mkdir(exist_ok=True)

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(skill / "SKILL.md", "power-of-7-discovery/SKILL.md")
    z.write(team, "power-of-7-discovery/references/team.md")
print(out)
