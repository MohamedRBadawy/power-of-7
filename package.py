"""Build the .skill files into dist/.

    python package.py                     uses the template team.md
    python package.py path/to/team.md     uses your team's settings
"""
import pathlib
import sys
import zipfile

root = pathlib.Path(__file__).resolve().parent
team = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "team.md"
dist = pathlib.Path("dist")
dist.mkdir(exist_ok=True)

for skill in sorted((root / "skills").iterdir()):
    out = dist / f"{skill.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in skill.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
            z.write(f, f"{skill.name}/{f.relative_to(skill).as_posix()}")
        z.write(team, f"{skill.name}/references/team.md")
    print(out)
