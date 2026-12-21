"""Build dist/power-of-7.zip: one file with all the skills, uploaded to Claude once.

    python package.py                     uses the template team.md
    python package.py path/to/team.md     uses your team's settings

dist/one-by-one/ has the same skills as separate files, for accounts that cannot upload a plugin,
and for giving a candidate the discovery skill alone.

    python package.py --check some.zip    says whether Claude would accept a zip as a plugin, and why not
"""
import json
import pathlib
import re
import sys
import zipfile


def problems(path):
    """What Claude's "Upload plugin" would refuse in this zip. An empty list means it is fine."""
    if not zipfile.is_zipfile(path):
        return ["it is not a zip file"]
    found = []
    with zipfile.ZipFile(path) as z:
        names = [name for name in z.namelist() if not name.endswith("/")]
        manifests = [name for name in names if name.endswith(".claude-plugin/plugin.json")]
        if len(manifests) != 1 or manifests[0].count("/") > 2:
            inside = " It holds separate .skill files, which cannot be uploaded together." if any(
                name.endswith(".skill") for name in names) else ""
            return ["there is no .claude-plugin/plugin.json at the top, or in one top folder." + inside]
        top = manifests[0][:-len(".claude-plugin/plugin.json")]
        if any(not name.startswith(top) for name in names):
            found.append("there are files beside the plugin's folder")
        if any("\\" in name for name in names):
            found.append("folder names use a backslash")
        manifest = json.loads(z.read(manifests[0]))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", manifest.get("name", "")):
            found.append("the plugin's name must be lowercase words joined by hyphens")
        folders = sorted({name[len(top):].split("/")[1] for name in names if name[len(top):].startswith("skills/")})
        if not folders:
            found.append("there are no skills in it")
        for folder in folders:
            skill = f"{top}skills/{folder}/SKILL.md"
            text = z.read(skill).decode("utf-8") if skill in names else ""
            name, description = (re.search(rf"(?m)^{field}: *(.+)$", text) for field in ("name", "description"))
            if not text:
                found.append(f"{folder} has no SKILL.md")
            elif not name or name[1].strip() != folder:
                found.append(f"{folder}: its folder and its name are different")
            elif not description or len(description[1]) > 1024 or "<" in description[1]:
                found.append(f"{folder}: its description is missing, too long or has a < in it")
    return found


if sys.argv[1:2] == ["--check"]:
    if len(sys.argv) != 3:
        sys.exit("Say which zip to check: python package.py --check some.zip")
    wrong = problems(sys.argv[2])
    sys.exit("Claude would refuse this file:\n- " + "\n- ".join(wrong) if wrong else print("OK: this can be uploaded as one plugin."))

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
wrong = problems(dist / "power-of-7.zip")
if wrong:
    (dist / "power-of-7.zip").unlink()
    sys.exit("Not made, because Claude would refuse it:\n- " + "\n- ".join(wrong))
print(f"Checked. Upload this one file to Claude, as it is: {(dist / 'power-of-7.zip').relative_to(root)} (version {version})")
