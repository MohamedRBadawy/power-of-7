"""Build dist/power-of-7.zip: one file with all the skills, uploaded to Claude once.

    python package.py                       uses the template team.md
    python package.py path/to/team.md       uses your team's settings
    python package.py old/power-of-7.zip    keeps the settings of a file you already have

    python package.py --check some.zip      says whether Claude would accept a zip as a plugin, and why not
    python package.py --new-version 1.5     after changing the skills: records the new version

Also made, for the contact:
    dist/join-page/     the two files of the public page behind an invitation (nothing private in them)
    dist/one-by-one/    the same skills as separate files, for accounts that cannot upload a plugin
"""
import hashlib
import io
import json
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
MEMBER = ROOT / "skills/power-of-7-member"
DISCOVERY = "power-of-7-discovery"

# One copy of the first-run explanation, the sharing rules, the record formats, the decision method, the advice on
# people and the team page. Every member skill gets all of them, so any of them can start a team and refresh the page.
SHARED = {f"references/{name}": MEMBER / "references" / name
          for name in ("start.md", "sharing.md", "protocol.md", "decisions.md", "people.md", "gates.md")}
SHARED.update({name: ROOT / "skills/power-of-7-map" / name for name in ("references/data.md", "assets/team-map.html")})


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


def source_files(folder):
    for f in sorted(folder.rglob("*")):
        name = f.relative_to(folder)
        if f.is_file() and not any(part.startswith((".", "__")) for part in name.parts):
            if not name.as_posix().endswith("references/team.md"):
                yield name.as_posix(), f.read_bytes()


def fingerprint():
    """Six characters that change whenever any skill or the join page changes."""
    total = hashlib.sha256()
    for folder in ("skills", "join-page"):
        for name, content in source_files(ROOT / folder):
            total.update(f"{folder}/{name}".encode() + content.replace(b"\r\n", b"\n"))
    return total.hexdigest()[:6]


def field(text, label):
    """A filled-in line of team.md, or nothing if it is missing or still a [placeholder]."""
    found = re.search(rf"(?mi)^- \*\*{re.escape(label)}:\*\* *(.+)$", text)
    value = found[1].strip() if found else ""
    return "" if value.startswith("[") else value


def read_settings(path):
    if not zipfile.is_zipfile(path):
        return path.read_text(encoding="utf-8-sig")
    with zipfile.ZipFile(path) as z:
        inside = [name for name in z.namelist() if name.endswith("power-of-7-member/references/team.md")]
        if not inside:
            sys.exit(f"{path.name} has no team settings in it.")
        return re.sub(r"(?m)^\*\*Skills version:\*\*.*\n?", "", z.read(inside[0]).decode("utf-8")).rstrip() + "\n"


def for_candidates(settings):
    """What someone outside the team may read: no address, nothing about how the team works."""
    text = re.sub(r"(?msi)^## *(How we work|كيف نعمل).*?(?=^## |\Z)", "", settings)
    kind = (field(text, "Type").split() or ["none"])[0].strip("`,")
    text = re.sub(r"(?ms)^## Shared space.*?(?=^## |\Z)", f"## Shared space\n\n- **Type:** {kind}\n\n", text)
    text = re.sub(r"(?mi)^.*\*\*Location.*\n?", "", text)
    return re.sub(r"(?m)^Fill this in before.*\n\n?", "", text)


args = sys.argv[1:]
if args[:1] == ["--check"]:
    if len(args) != 2:
        sys.exit("Say which zip to check: python package.py --check some.zip")
    wrong = problems(args[1])
    if wrong:
        sys.exit("Claude would refuse this file:\n- " + "\n- ".join(wrong))
    sys.exit(print("OK: this can be uploaded as one plugin."))
if args[:1] == ["--new-version"]:
    if len(args) != 2 or not re.fullmatch(r"\d+\.\d+", args[1]):
        sys.exit("Say the new number: python package.py --new-version 1.5")
    (ROOT / "VERSION").write_text(f"{args[1]}\n{fingerprint()}\n", encoding="utf-8", newline="\n")
    sys.exit(print(f"Version {args[1]} recorded."))

team = pathlib.Path(args[0]) if args else ROOT / "team.md"
if not team.is_file():
    sys.exit(f"Team settings not found: {team}")
settings = read_settings(team)
blanks = re.findall(r"\[[^\]]+\]", (ROOT / "team.md").read_text(encoding="utf-8"))
left = sum(blank in settings for blank in blanks)
if left:
    print(f"Note: {left} field(s) in the team settings are not filled in. The skills will ask for what they need.")

recorded = (ROOT / "VERSION").read_text(encoding="utf-8").split()
version = recorded[0]
if recorded[1:] != [fingerprint()]:
    # Two different sets of skills must never carry the same number.
    version += f" (changed: {fingerprint()})"
    print(f"Note: the skills are not the ones recorded as {recorded[0]}, so they are labelled {version}.")
    print("      After changing them on purpose, run: python package.py --new-version <number>")
label = f"\n\n**Skills version:** {version}\n"
candidate_settings = for_candidates(settings).rstrip() + label
settings = settings.rstrip() + label


def zipped(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, content in files:
            z.writestr(name, content)
    return out.getvalue()


def files_of(skill):
    """Every file of one skill, as (path inside the skill, content)."""
    yield from source_files(skill)
    if skill.name == DISCOVERY:
        yield "references/team.md", candidate_settings.encode("utf-8")
        return
    yield "references/team.md", settings.encode("utf-8")
    for name, f in SHARED.items():
        if not (skill / name).is_file():
            yield name, f.read_bytes()
    if skill == MEMBER:
        for name, content in join_page.items():
            yield f"assets/join-page/{name}", content


discovery_files = [(f"{DISCOVERY}/{name}", content) for name, content in files_of(ROOT / "skills" / DISCOVERY)]
address = field(settings, "Join page").rstrip("/")
page = (ROOT / "join-page/README.md").read_text(encoding="utf-8").format(
    team=field(settings, "Team name (English)") or "our team",
    team_ar=field(settings, "Team name (Arabic)") or field(settings, "Team name (English)") or "فريقنا",
    contact=field(settings, "Contact person (receives profiles)") or "the person who invited you",
    contact_ar=field(settings, "Contact person (Arabic)") or "اللي عزمك",
    link=f"{address}/raw/main/{DISCOVERY}.skill" if address.startswith("https://github.com/") else f"../../raw/main/{DISCOVERY}.skill",
    version=version)
join_page = {"README.md": page.encode("utf-8"), f"{DISCOVERY}.skill": zipped(discovery_files)}

# The join page is public. Stop if anything private reached it, whatever the reason.
how = re.search(r"(?msi)^## *(?:How we work|كيف نعمل)[^\n]*\n(.*?)(?=^## |^\*\*Skills version|\Z)", settings)
private = [line.strip(" -") for line in (how[1].splitlines() if how else [])]
private += re.findall(r"https?://[^\s)]+", field(settings, "Location")) or [field(settings, "Location")]
public = page + "\n".join(content.decode("utf-8") for _, content in discovery_files)
leaked = [text for text in private if len(text) > 8 and text in public]
if leaked:
    sys.exit("Not made: this private text would become public on the join page:\n- " + "\n- ".join(leaked))

plugin = {
    "name": "power-of-7",  # Claude's permanent name for it: a new version must keep it
    "version": f"{recorded[0]}.0",
    "description": "For members of a Power of 7 team: takes one real problem to one paying customer in 30 days, in Arabic and English.",
    "author": {"name": "Power of 7"},
    "license": "MIT",
}
dist = ROOT / "dist"
for folder in (dist / "one-by-one", dist / "join-page"):
    folder.mkdir(parents=True, exist_ok=True)
for old in [*dist.glob("*.skill"), *dist.glob("one-by-one/*.skill")]:
    old.unlink()
for name, content in join_page.items():
    (dist / "join-page" / name).write_bytes(content)

everything = [("power-of-7/.claude-plugin/plugin.json", json.dumps(plugin, indent=2)),
              ("power-of-7/LICENSE", (ROOT / "LICENSE").read_bytes())]
for skill in sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md")):
    files = [(f"{skill.name}/{name}", content) for name, content in files_of(skill)]
    (dist / "one-by-one" / f"{skill.name}.skill").write_bytes(zipped(files))
    everything += [(f"power-of-7/skills/{name}", content) for name, content in files]
target = dist / "power-of-7.zip"
target.write_bytes(zipped(everything))
wrong = problems(target)
if wrong:
    target.unlink()
    sys.exit("Not made, because Claude would refuse it:\n- " + "\n- ".join(wrong))
print(f"Checked. Upload this one file to Claude, as it is: dist/power-of-7.zip (version {version})")
print("Members only: never send it to someone who has not been accepted. For them: dist/join-page")
