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

1. Every record has a date and an author. Dates are YYYY-MM-DD with the digits 0-9, in both languages.
2. Each contribution and session gets its own file, so two people never overwrite each other.
3. People correct their own records. A correction adds an "Updated: date" line.
4. Record what happened, not what is hoped for. A promise is a promise until someone does it.
5. No passwords, client secrets or other people's private details.
6. Other skills read these records. Keep the labels and their order as below, in Arabic or English, and do not mix the two in one file. Write each person's name exactly as in their profile's title. File names use Latin letters, digits and hyphens only.

## Formats

**Profile:** the file the discovery conversation produced, with this line added under its date ("Joined" is the day they were accepted):

```markdown
**Joined:** YYYY-MM-DD · **Last updated:** YYYY-MM-DD
**تاريخ الانضمام:** YYYY-MM-DD · **آخر تحديث:** YYYY-MM-DD
```

**Contribution** (dated the day the work was done):

```markdown
# [Short title]

- **Date:** YYYY-MM-DD
- **By:** [name]
- **Type:** work / idea / connection / decision / money or tools
- **Project:** [name, or "none"]

[Two or three sentences: what was done, and a link if there is one.]
```

```markdown
# [عنوان قصير]

- **التاريخ:** YYYY-MM-DD
- **بواسطة:** [الاسم]
- **النوع:** عمل / فكرة / تواصل / قرار / مال أو أدوات
- **المشروع:** [الاسم، أو "لا يوجد"]

[جملتان أو ثلاث: ما الذي أُنجز، ورابط إن وُجد.]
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
| | | | no |
```

```markdown
# جلسة YYYY-MM-DD

**سجّلها:** [الاسم]
**الحضور:** [الأسماء]

## القرارات
- [القرار]

## التعهدات
| من | ماذا | الموعد | تم؟ |
|---|---|---|---|
| | | | لا |
```

"Done?" is `yes`, `no` or `dropped` (`نعم`، `لا`، `أُلغي`). At the start of a session record, carry over every promise from the previous one that is still `no`, keeping its original date and adding "(from YYYY-MM-DD)" / "(من YYYY-MM-DD)", the session where it was first made. If its owner gives a new date, put that in "By when" and add the first one to the note: "(from YYYY-MM-DD, was due YYYY-MM-DD)" / "(من YYYY-MM-DD، وكان موعده YYYY-MM-DD)". The latest record therefore always holds every open promise.
