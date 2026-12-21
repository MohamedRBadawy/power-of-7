# Map data

Keep the shape of the sample in `assets/team-map.html`. Records may be in Arabic or English: match them by their labels and by people's names. If a name in a record matches no profile, or could match two, ask who it is; a member with no profile goes in with their name and whatever a project record says about them.

| Field | Take it from | Notes |
|---|---|---|
| `lang` | The team's working language | `en` or `ar`; `ar` turns the page right to left |
| `team`, `updated`, `updatedBy` | `team.md`, today, the person asking | |
| `lastRecord` | The date of the newest record you read, not today | YYYY-MM-DD |
| `sources` | What you actually read | For example "4 profiles, 2 projects; no session records" |
| `members[].id`, `name` | Profile | `id` is a short unique word |
| `members[].brings`, `needs` | Profile | One short line each, from "What is distinctive" (or "What they think they would add") and "What they need to do their best work"; empty if the profile has none. Do not repeat these two in `profile` |
| `members[].hours`, `until`, `limits` | Profile: hours a week, "Committed until", "Limits"; hours may come from a project record if there is no profile | Hours is one number: the lower end of a range, or `null` if not given. `until` is a date or empty. `limits` is one short line, without health or family reasons |
| `members[].built`, `profile` | Profile | The full profile as its owner shared it: `built` is a list, one line for each thing under "What they have built"; `profile` is a list of `["label", "text"]` for every other line, in the profile's order and with its own labels; for the last section, use its heading as the label. Leave out the lines at the top (dates, language, "Newcomers may see"), hours, "Committed until" and "Limits" (they have their own fields), and whatever "Not on the map" names |
| `members[].maxIdeas` | Profile, "Limits" | A number, only if they gave one |
| `members[].spent` | The member's latest weekly message, or "Spent" in the latest session record | Hours a week, or `null` if not given |
| `members[].evidence` | "What they have built", or evidence in a project record that names them | Keys `"1"` to `"5"`, the stages. Add one only for something they have done that fits that stage, in a few words. No example, no key. |
| `projects[]` | Project records | `stage` 1 to 5, `status` `active`/`paused`/`stopped`, `checksMet` from "Checks met", `ownershipAgreed` true/false (true for a one-person idea), `next` from "Next step" |
| `projects[].proof`, `check30` | "Customer proof", "30-day check" | `{"level": "paid"/"committed"/"none", "what": one line without the customer's name, "date": YYYY-MM-DD}`; `check30` is a date |
| `projects[].needs[]` | "What this idea needs" | `what`; `kind` is `skill`/`experience`/`field`; `covered` is true only if the record names a member with evidence; `by` is the list of those members' ids |
| `projects[].built[]` | "Built so far" | `date`, `what`, `by` (ids), `link` (only an address starting with https) |
| `projects[].interest` | "Interest" | For each member's id, `lead`/`help`/`advise`/`no`. Not asked, no entry |
| `projects[].roles[]` | Roles table | `member` is an `id`; `role` is `lead`/`helper`/`challenger`, one entry per role; if a later session record says something different, say so and offer to update the project first; `agreed` is false while proposed; `hours` a week |
| `promises[]` | The latest session record, plus each member's "Next" in a weekly message dated after it | Open ones only: `member`, `what`, `by` (YYYY-MM-DD), `done` false |
| `kept` | The last four weeks of weekly messages and session records | `{"done": n, "due": n}` for the whole team, counted as `references/protocol.md` says; each promise once, by its latest state. `null` if nothing has come due |
| `projects[].pages` | `studies/idea-name/` | Keys `"1"` to `"7"`, the page numbers: `{"sure": "high"/"medium"/"low", "by": id, "answer": one short line}`. No page, no key |
| `thoughts[]` | "Who thought of what" in the project records | `idea`, `date`, `by` (list of ids), `withClaude` true if the record says so, `kind` `gap`/`doubt`/`solution`/`cheaper`/`test`/`link`, `what`, `state` `new`/`testing`/`used`/`dropped`, `result` |
| `helpers[]` | "People who can help" in the project records | `idea`, `who` (a description, never a name unless the record says that person agreed), `through` id, `helps`, `state` `idea`/`asked`/`helped`/`later` (without the date), `next`. Leave out anyone described as a possible member |
| `decisions[]` | `decisions/` and changes to how the team works, for the last 3 months | `what`, `date`, `review`, `result` from "What happened" |
| `ways[]` | "How we work" in `team.md` | One line each |
| `extra[]`, `layout` | "How we work" in `team.md`, where it speaks about the map | See below |
| `guest` | Only on a page for a new person | See below. Never on the team's map |
| `suggestion` | `references/decisions.md` | `move` and `why`, one line each, for the team, from shared records only |

Write the text values in the map's language, and keep names as they are in the profiles.

Stages for `evidence`: 1 understanding a problem, 2 getting people to pay or commit, 3 building or delivering, 4 selling and collecting payment, 5 running something repeatedly.

## A page for a new person

The same page, for one person, saved as `for-[name].html` (Latin letters). **Start from empty data and add only approved lines. Never start from the team's map and take things out:** everything in the data can be read in the file, shown or not.

```json
{"sample": false, "lang": "en", "team": "...", "updated": "YYYY-MM-DD", "lastRecord": "YYYY-MM-DD",
 "guest": {"name": "...", "why": "why this person was invited", "know": ["hours expected", "whether anyone is paid", "whether ownership is agreed", "whether a customer has paid"], "task": "suggested first task, or empty", "later": ["what comes later, and after which step"]},
 "projects": [{"name": "...", "about": "the idea in one paragraph", "stage": 2, "status": "active", "built": [], "needs": []}],
 "members": [{"id": "m1", "name": "...", "brings": "...", "built": []}]}
```

- Ideas: only what "Newcomers may see" allows in that project record. Members: only what each one allows in their own profile. In `by`, use only members who are on the page.
- `why` comes from the member who suggested the person, in their words. `know` always holds the four answers in the example, also when the answer is "no", without names or details.
- Use `members[].profile` only for a member who chose "full profile", and never a line under "Not on the map". Leave out `hours`, `promises`, `kept`, `helpers`, `decisions`, `suggestion`, `sources` and `updatedBy`.
- Before handing it over, list every line of the data in the chat for the contact to approve, and check that no customer, no other member and no other idea is named in it.

## Changing the map for a team

A team can shape the page without touching its code. Write what they agreed under "How we work" in `team.md`, in plain words, so that every later update keeps it, and put it in the data:

- **Order and hiding:** `"layout": {"order": ["promises", "thoughts"], "hide": ["cover"]}`. Whatever is in `order` comes first, the rest follows as usual. The names: `customers`, `strength`, `move` (best next move), `built`, `combine` (try a combination), `who` (who is working on what), `ideas` (by stage), `thoughts` (who thought of what), `helpers` (people who can help), `needs` (what the ideas need), `studies`, `cover` (who can lead what), `members`, `promises`, `decisions`, `ways` (how we work), and `extra:id` for the team's own. Customers can be moved but not hidden.
- **A new section:** add to `extra` an `id` in Latin letters, a `title` and any of `text`, `list` (lines) or `head` and `rows` (a table), for example `{"id": "budget", "title": "Budget", "head": ["What", "Cost"], "rows": [["Printing", "40"]]}`. Fill it from records, like everything else, and say in `team.md` which record it comes from.

If they want something this cannot do, note it in `feedback/`.
