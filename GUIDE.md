# Guide

For when the [first page](README.md) is not enough. The **contact** is the person who set the team up, probably you.

## The team repository

A private online folder that holds what members agreed to share, so nobody has to send files around. Each member's own files stay on their computer. Say "Make our team repository" and Claude goes through this with you, or do it yourself. The skills also call it the shared space. Use one of these.

**GitHub (recommended).** It keeps old versions and shows who added what. Make a new repository for your team; never use a copy of the public Power of 7 page.

1. Create a free account at github.com and press **+ → New repository**. A repository is an online folder.
2. Name it, choose **Private**, turn on **Add README**, and create it.
3. **Check it is private,** as below, before you put anything in it.
4. When someone becomes a member, open **Settings → Collaborators → Add people** and enter their exact username. Ask them for it first: a wrong one lets a stranger in. They need their own free account, and must accept the invitation GitHub emails them.

**Google Drive.** Create a folder, and **check it is private,** as below. When someone becomes a member, share it with their own Google address only, never "Anyone with the link". In the sharing settings, turn off "Editors can change permissions and share".

**Is it private?** Open its address in a private (incognito) browser window. You should get an error or a sign-in page, not your files. Check again whenever you change who has access.

**Move in.** Start a new chat, attach your `team.local.md`, and send the text from step 1 of the first page again. When Claude asks where records live, give it the address of your shared space; your other answers are kept. You get a new `power-of-7.zip`. Remove the old version from Claude, add the new one, then upload to the shared space:

- the new `power-of-7.zip`,
- your start page,
- a copy of the new `team.local.md`, renamed `team.md`,
- your profile, your idea and the team page, each one after Claude shows you the exact text and you say yes.

From then on, a new member needs only two things: access, and the address. Whoever has access can read everything there, old versions included, so give it only to members, and never put a review of a person there.

## Making it your own

- **How the skills work.** When one gets in the way, a member says "The skill should ..." and Claude writes a short note. Once a month the team picks one change. It goes under "How we work" in the `team.md` at the top of your shared space, and the skills follow it from then on, with nothing to reinstall. With no shared space, send members the changed `team.md` to attach.
- **The page.** Say "Change the map": sections can be moved, hidden or added. It has a "Try a combination" table, where you change who does what and see at once what each idea would lack and who would be over their time.
- **For every team.** If your change would help others, Claude writes a short text with no names or ideas in it, which you can post under **Issues** at the top of the public Power of 7 page. Improvements start there.
- **New versions.** The number in [VERSION](VERSION) is the newest. To update, start a new chat, attach your current `team.md`, and send the text from step 1 of the first page again. Your settings and changes are kept. Remove the old version from Claude before you upload the new one, then send members the new file.

## How someone joins

| Step | What happens |
|---|---|
| 1. Short profile | Five questions, about 10 minutes, with nothing installed |
| 2. Accepted | They see their own page, often try one small task, and the team says yes |
| 3. Access and skills | They get into the team repository and upload one file, `power-of-7.zip` |
| 4. Profile shared | They choose which lines the team may read |
| 5. First week | One weekly message, and a role or a small task |

## How an idea moves

| Stage | What you discuss | What you write |
|---|---|---|
| 1. Idea | Who has the problem, how they cope today, what could sink the idea | Idea record, problem, current situation |
| 2. Validation | Who pays and how much, what could stop us, how we share ownership | Customers, risks, ownership agreement |
| 3. Build | The smallest version, a cheaper way, the cost per customer | Solution, costs |
| 4. First revenue | The price, the next customer, what was promised | The decision on the price |
| 5. Repeat | What depends on one person | A normal week |

Each document is about one page, and none is needed before its stage. Each stage has [three checks](skills/power-of-7-project/references/stages.md) that need evidence. A discussion always goes the same way: your own view first, someone challenges it, then the cheapest test that would settle it. The team page shows, for each idea, where it stands, which checks have evidence, what still has to be written and what is being discussed.

## Starting another team

Any member can write "Start a new team". Claude gives them a `team.md` for that team, to attach to each chat about it or keep at the top of its own shared space. Nothing carries over from the first team unless they choose it.

Before inviting people, make that team's own `power-of-7.zip` with step 1 of the first page. The one you already have belongs to your first team: it holds its settings and its address, so do not send it to anyone in another team. If you are in two teams, keep one installed and attach the other team's `team.md` to its chats.

## Reviewing someone you do not know

Fill in `review-guide-template.md` on your own computer. Attach it with their profile in a new chat, and say "review this candidate". The guide and the review are for you alone. They get no score or verdict. If they do not join, delete both, and their profile.

## What is recorded, and where

On your computer, keep one folder for each team:

| In it | What it holds |
|---|---|
| `only-mine` | Everything you write. It stays here unless you say yes |
| `shared` | Exact copies of what you shared, so you always know |
| `team.md` and `team-map.html` | The team's settings and its page |

Claude in the browser cannot save into this folder by itself: it gives you the file and says where to put it. The [sharing steps](skills/power-of-7-member/references/sharing.md) say how something goes from your computer to the team, and how to take it back.

The [documentation protocol](skills/power-of-7-member/references/protocol.md) says what is recorded, by whom and where. People from outside are described, not named, unless they agree. Members see each other's full profile as each one shared it; a new person sees only the parts a member marked as fine for newcomers. Anyone can have their profile removed at any time. On GitHub, a deleted file stays in the history; Claude explains what is left and how to clear it.

## The skills

| Skill | What it does |
|---|---|
| `power-of-7-discovery` | The 10-minute profile, and a full 45-minute conversation for people who stay ("Start my discovery" / "ابدأ جلسة الاكتشاف") |
| `power-of-7-member` | The explanation on day one, the team repository, sharing, the way in, invitations, weekly messages, connections, profiles, time, new teams |
| `power-of-7-project` | One idea through five stages to revenue: studies, credit for each thought, needs, roles, ownership, evidence; matching people to several ideas |
| `power-of-7-synthesis` | The weekly session: thoughts that need an answer, one introduction, decisions, promises |
| `power-of-7-map` | The team's one page from day one: what is known, next steps, open questions; and a separate page for each new person |

## Adding the skills one by one

Only if your Claude has no **Upload plugin**. On a company account, first ask whoever manages it whether members may add plugins. Otherwise, ask the chat that made your files for the five files in `dist/one-by-one`. Then open **Customize → Skills → + → Create skill → Upload a skill**, and add them one after another.

If you use Python: copy `team.md` to `team.local.md`, fill it in, and run `python package.py team.local.md`.
