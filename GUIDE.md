# Guide

For when the [first page](README.md) is not enough. The **contact** is the person who set the team up, probably you.

## A shared space

A private online folder where the team's records live, so nobody has to send files around. Use one of these.

**GitHub (recommended).** It keeps old versions, and Claude can guide you.

1. Create a free account at github.com and press **+ → New repository**. A repository is an online folder.
2. Name it, choose **Private**, turn on **Add README**, and create it.
3. **Check it is private,** as below, before you put anything in it.
4. When someone becomes a member, open **Settings → Collaborators → Add people** and enter their exact username. Ask them for it first: a wrong one lets a stranger in. They need their own free account, and must accept the invitation GitHub emails them.

**Google Drive.** Create a folder, and **check it is private,** as below. When someone becomes a member, share it with their own Google address only, never "Anyone with the link". In the sharing settings, turn off "Editors can change permissions and share".

**Is it private?** Open its address in a private (incognito) browser window. You should get an error or a sign-in page, not your files. Check again whenever you change who has access.

**Move in.** Start a new chat, attach your `team.local.md`, and send the text from step 1 of the first page again. When Claude asks where records live, give it the address of your shared space; your other answers are kept. You get new `.skill` files. Add them to Claude in place of the old ones, then upload to the shared space:

- the five new `.skill` files,
- your start page,
- a copy of the new `team.local.md`, renamed `team.md`.

From then on, a new member needs only two things: access, and the address. Whoever has access can read everything there, old versions included, so give it only to members, and never put a review of a person there.

## Making it your own

- **How the skills work.** When one gets in the way, a member says "The skill should ..." and Claude writes a short note. Once a month the team picks one change. It goes under "How we work" in the `team.md` at the top of your shared space, and the skills follow it from then on, with nothing to reinstall. With no shared space, send members the changed `team.md` to attach.
- **The map.** Say "Change the map": sections can be moved, hidden or added. It has a "Try a combination" table, where you change who does what and see at once what each idea would lack and who would be over their time.
- **For every team.** If your change would help others, Claude writes a short text with no names or ideas in it, which you can post under **Issues** at the top of the public Power of 7 page. Improvements start there.
- **New versions.** The number in [VERSION](VERSION) is the newest. To update, start a new chat, attach your current `team.md`, and send the text from step 1 of the first page again. Your settings and changes are kept.

## Starting another team

Any member can write "Start a new team". Claude gives them a `team.md` for that team, to attach to each chat about it or keep at the top of its own shared space. Nothing carries over from the first team unless they choose it.

Before inviting people, make that team's own `.skill` files with step 1 of the first page. The `.skill` files you already have belong to your first team: they hold its settings and its address, so do not send them to anyone in another team.

## Reviewing someone you do not know

Fill in `review-guide-template.md` on your own computer. Attach it with their profile in a new chat, and say "review this candidate". The guide and the review are for you alone. They get no score or verdict. If they do not join, delete both, and their profile.

## What is recorded

The [documentation protocol](skills/power-of-7-member/references/protocol.md) says what is recorded, by whom and where. People from outside are described, not named, unless they agree. Members see each other's full profile as each one shared it; a new person sees only the parts a member marked as fine for newcomers. Anyone can have their profile removed at any time. On GitHub, a deleted file stays in the history; Claude explains what is left and how to clear it.

## The skills

| Skill | What it does |
|---|---|
| `power-of-7-discovery` | The 10-minute profile, and a full 45-minute conversation for people who stay ("Start my discovery" / "ابدأ جلسة الاكتشاف") |
| `power-of-7-member` | The way in, invitations, weekly messages, connections, profiles, time, new teams |
| `power-of-7-project` | One idea through five stages to revenue: studies, credit for each thought, needs, roles, ownership, evidence; matching people to several ideas |
| `power-of-7-synthesis` | The weekly session: thoughts that need an answer, one introduction, decisions, promises |
| `power-of-7-map` | The one shared page, and a separate page for each new person |

If you use Python: copy `team.md` to `team.local.md`, fill it in, and run `python package.py team.local.md`.
