# Power of 7

A Claude skill that runs a 45 to 60 minute self-discovery conversation with someone who wants to join a team, in Arabic or English. It produces a short profile of what they have built, how they think, what they bring and what they need.

It is a conversation, not an assessment: the candidate gets no score or verdict, and nothing is sent unless they send it.

| Skill | For | What it does |
|---|---|---|
| `power-of-7-discovery` | Candidates | The conversation, with a progress line, ending in a profile |
| `power-of-7-member` | Accepted members | Records profiles, contributions and session decisions; optionally deepens a profile from the member's own history, with approval of every line |
| `power-of-7-project` | Accepted members | Takes an idea through five stages to revenue, with a lead, helpers and a challenger at each, and evidence checks between stages |
| `power-of-7-map` | Accepted members | Keeps one shared page: who works on what, where each idea stands, who can lead which stage, time and promises |

The [documentation protocol](skills/power-of-7-member/references/protocol.md) says what is recorded, by whom and where.

## Set up for your team

1. Copy `team.md` to a file outside this repo, or to `team.local.md`, and fill it in.
2. Build the skills with your settings:

   ```
   python package.py team.local.md
   ```

3. Upload the files in `dist/` wherever you manage your skills in Claude. Give candidates `power-of-7-discovery.skill`, and give `power-of-7-member.skill`, `power-of-7-project.skill` and `power-of-7-map.skill` to people you accept.

## Shared space (optional)

Without one, members pass files to the contact by hand. To have one:

- **GitHub (recommended):** create a new **private** repository with the folders `members/`, `contributions/`, `sessions/` and `projects/` (put a short `README.md` in each, because Git does not keep empty folders), add members as collaborators, and put its address in your team settings.
- **Drive:** create the same folders, share them with named people only, and put the link in your team settings.

Never keep profiles in this repository or a fork of it: it is public.

## Reviewing profiles

Fill in a private copy of `review-guide-template.md` with your members and open roles. Attach it, with the candidate's profile, in a new chat.

## What candidates can see

Everything inside the discovery `.skill` file, including your team settings and the shared space address. Access to the shared space itself is what keeps it private. Keep member details and selection criteria in your private review guide.

## License

MIT. See [LICENSE](LICENSE).
