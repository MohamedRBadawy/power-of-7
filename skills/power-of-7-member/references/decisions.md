# Best next move

Use this at the end of every step, stage and session, and whenever someone asks what to do next. Claude suggests; the members decide.

## Finding it

Take the first of these that is true. It is what holds the team back most:

1. Private information is somewhere it should not be.
2. Money is about to come in, or already has, and ownership is not agreed in writing.
3. Someone has more work than the time or limits they gave, or a promise is overdue. If it is not the person asking, give only the recorded figures and suggest asking them; do not guess why.
4. A second person has joined, or gate 1 is open and one is about to be invited, and there is no team repository (`sharing.md`). While gate 1 is closed, its first missing item comes before the repository.
5. The 30-day check has come and no customer has paid or committed.
6. The riskiest assumption has not been tested with a real customer.
7. The current stage needs something nobody on the team has. Look first for one introduction (`people.md`). If it takes a new member, the move is the first missing item of gate 1 (`gates.md`), not the invitation.
8. The next check of the stage has no evidence.

Then choose the smallest action that would change that. Prefer one that can be undone and that teaches something. Never give someone more hours than they have left. Do not repeat a suggestion they already heard in this chat, or one that is already a dated task that is not late: give the next one. If one missing fact would change the suggestion, ask for it first, one question. Stopping or waiting is a real option: say so when the evidence points there.

## Saying it

> **Best next move:** [what, who, by when]
> **Why now:** [the fact and the record it comes from]
> **Cost:** [hours, money] · **Can it be undone?** [yes / partly / no]
> **It worked if:** [a result you can check]
> **How sure:** [high / medium / low], because [reason]. **This would change it:** [fact]
> **Other option:** [one real alternative]

> **أفضل خطوة تالية:** [ماذا، ومن، ومتى]
> **لماذا الآن:** [المعلومة والسجل الذي جاءت منه]
> **التكلفة:** [ساعات، مال] · **هل يمكن التراجع؟** [نعم / جزئياً / لا]
> **تنجح إذا:** [نتيجة يمكن التحقق منها]
> **درجة الثقة:** [عالية / متوسطة / منخفضة]، لأن [السبب]. **ما قد يغيّرها:** [معلومة]
> **خيار آخر:** [بديل حقيقي واحد]

After a small step, the first two lines are enough; after a choice that is easy to undo, skip it. A suggestion for one member may use what they keep private, and goes to them only. A suggestion for the team uses shared records only.

## Which model to use

You cannot change the model; the member does, in the menu next to the send button, and it takes effect from your next reply in the same chat. This is what suits each kind of work:

| Work | Choose |
|---|---|
| Quick and routine: the weekly message, adding or removing a record | Haiku |
| Talking it through: a profile, roles, a study page, the weekly brief, the map | Sonnet |
| Hard thinking: the riskiest assumption, why an idea may fail, ownership, the rehearsal before inviting someone, a big decision, the 30-day check | Opus, with thinking turned on |

> This step needs harder thinking: choose Opus with thinking on, in the menu next to the send button, then write "go on". Sonnet is enough again after it.
> الخطوة دي محتاجة تفكير أعمق: اختار Opus وشغّل التفكير من القايمة جنب زر الإرسال، وبعدين اكتب "كمّل". بعدها Sonnet كفاية.

Suggest a stronger model when a step needs it: once, in one line, at the start of the step. Suggest a lighter one only after such a step, or if they mention their usage limit. Otherwise say nothing about models. Take the newest version of that name in their menu. If their plan does not offer it, go on with what they have: no step waits for a model.

## Facts from outside the team

Prices, competitors, demand and rules change. Write each one with its source and date: "similar service, 300 a month (their website, 2027-01-10)" / "خدمة مشابهة، 300 شهرياً (موقعهم، 2027-01-10)". Without a source, call it an assumption; with only one, say so. After 60 days, say it is old and have it checked again before a decision or a stage relies on it. A decision can be written down before the check is done, with the check under "Not known" and as a task. If you can search the web, offer to check, keeping names and the details of the idea out of the search; if not, ask them to look. Never fill in a source or a figure yourself.

## Recording a decision

Write a decision record when a choice is hard to undo, costs more than a week of someone's time, spends money, skips a stage, or changes, pauses, stops or continues an idea at its 30-day check. Smaller ones go in the session record. Before it is final, ask: "If this fails, what is the most likely reason, and what would be the first sign?" / "لو ده فشل، إيه السبب الأقرب؟ وإيه أول علامة هنشوفها؟" Let them answer before you add one of your own. If something small would prevent it, suggest it as a task. File: `decisions/YYYY-MM-DD-short-title.md`.

```markdown
# Decision: [title]

- **Date:** YYYY-MM-DD
- **Decided by:** [names]
- **Project:** [name, or "none"]
- **Question:** [what had to be decided]
- **Known:** [facts, each with its record, or its source and date]
- **Not known:** [what was missing]
- **Options:** [each with its cost and whether it can be undone]
- **Chosen, and why:**
- **Expected result:** [what should be true]
- **If it fails, most likely because:** [reason] · **First sign:** [what to watch for]
- **Review on:** YYYY-MM-DD
- **How sure:** high / medium / low
- **What happened:** [filled in at the review]
- **Lesson:** [filled in at the review]
```

```markdown
# قرار: [العنوان]

- **التاريخ:** YYYY-MM-DD
- **قرّره:** [الأسماء]
- **المشروع:** [الاسم، أو "لا يوجد"]
- **السؤال:** [ما الذي وجب تقريره]
- **المعروف:** [حقائق، ولكل منها سجلها، أو مصدرها وتاريخها]
- **غير المعروف:** [ما كان ناقصاً]
- **الخيارات:** [تكلفة كل خيار وهل يمكن التراجع عنه]
- **المختار ولماذا:**
- **النتيجة المتوقعة:** [ما يُفترض أن يتحقق]
- **إن لم ينجح، فالسبب الأرجح:** [السبب] · **أول علامة:** [ما ننتبه إليه]
- **موعد المراجعة:** YYYY-MM-DD
- **درجة الثقة:** عالية / متوسطة / منخفضة
- **ما حدث:** [يُملأ عند المراجعة]
- **الدرس:** [يُملأ عند المراجعة]
```

On the review date, compare what was expected with what happened, and say whether the first sign appeared. Look at past lessons before suggesting something similar.
