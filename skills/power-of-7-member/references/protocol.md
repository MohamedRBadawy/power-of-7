# Documentation protocol

## What gets recorded

| Record | Who writes it | When | Who sees it | File |
|---|---|---|---|---|
| Profile | The member | On joining, then every 3 months | Members | `members/firstname-lastname.md` |
| Contribution | Whoever did the work | As it happens | Members | `contributions/YYYY-MM-DD-name-short-title.md` |
| Session record | Whoever runs the session | After each session | Members | `sessions/YYYY-MM-DD.md` |
| Project | Whoever updates the idea, using the project skill | When roles, tasks or stage change | Members | `projects/short-name.md` |
| Team map | Whoever refreshes it, using the map skill | After profiles, projects or promises change | Members | `team-map.html` (one file, replaced each time) |
| Candidate review | The contact | On receiving a profile | The contact only | Outside the shared space |

## Rules

1. Every record has a date and an author.
2. Each contribution and session gets its own file, so two people never overwrite each other.
3. People correct their own records. A correction adds an "Updated: date" line.
4. Record what happened, not what is hoped for. A promise is a promise until someone does it.
5. No passwords, client secrets or other people's private details.

## Formats

**Profile:** the file the discovery conversation produced, plus:

```markdown
**Joined:** YYYY-MM-DD
**Last updated:** YYYY-MM-DD
```

**Contribution:**

```markdown
# [Short title]

- **Date:** YYYY-MM-DD
- **By:** [name]
- **Type:** work / idea / connection / decision / money or tools
- **Project:** [name, or "none"]

[Two or three sentences: what was done, and a link if there is one.]
```

**Session record:**

```markdown
# Session YYYY-MM-DD

**Recorded by:** [name]
**Present:** [names]

## Decisions
- [decision]

## Promises
| Who | What | By when | Done? |
|---|---|---|---|
| | | | |
```

At the start of a session record, carry over any promise from the previous one that is not done.
