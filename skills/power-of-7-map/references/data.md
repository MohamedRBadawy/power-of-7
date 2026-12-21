# Map data

Keep the shape of the sample in `assets/team-map.html`.

| Field | Take it from | Notes |
|---|---|---|
| `lang` | The team's working language | `en` or `ar`; `ar` turns the page right to left |
| `team`, `updated`, `updatedBy` | `team.md`, today, the person asking | |
| `sources` | What you actually read | For example "4 profiles, 2 projects; no session records" |
| `members[].id`, `name` | Profile | `id` is a short unique word |
| `members[].brings`, `needs` | Profile | One short line each |
| `members[].hours` | Profile, hours a week | A number, or `null` if not given |
| `members[].evidence` | "What they have built" | Keys `"1"` to `"5"`, the stages. Add one only for something they have done that fits that stage, in a few words. No example, no key. |
| `projects[]` | Project records | `stage` 1 to 5, `status` `active`/`paused`/`stopped`, `checksMet` out of all 15, `ownershipAgreed` true/false, `next` in one line |
| `projects[].roles[]` | Roles table | `member` is an `id`; `role` is `lead`/`helper`/`challenger`; `agreed` is false while proposed; `hours` a week |
| `promises[]` | Latest session records | `member`, `what`, `by` (YYYY-MM-DD), `done` |

Stages for `evidence`: 1 understanding a problem, 2 getting people to pay or commit, 3 building or delivering, 4 selling and collecting payment, 5 running something repeatedly.
