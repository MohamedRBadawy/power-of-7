# Studying an idea

What moves an idea is thinking: seeing the gap, doubting the right thing, finding a solution or a cheaper way. So an idea is studied one short page at a time, by the people working on it, only as far as its stage needs. A page is finished when it answers its question. Two things wait for pages: moving to the next stage, and inviting someone, which needs pages 1 to 5 as a first view (`gates.md`). Never hold up a talk with a customer for a page.

## The pages

| Page | The question it answers | Ready by the end of |
|---|---|---|
| 1-problem | Who has this problem, how often, and what does it cost them? | Stage 1 |
| 2-today | How do they cope today, who else offers something, and what is missing? | Stage 1 |
| 3-customers | Who pays, how much, and how do we reach them? | Stage 2 |
| 4-risks | What could stop this: law, safety, trust, one person we depend on? | Stage 2 |
| 5-solution | What is the smallest thing that solves it, and is there a cheaper way? | Stage 3 |
| 6-costs | What does one customer cost us, and what is left? | Stage 3 |
| 7-running | How does a normal week work without the person who started it? | Stage 5 |

Arabic page names, in the same order: المشكلة، الوضع الحالي، العملاء، المخاطر، الحل، التكاليف، التشغيل. File names stay in Latin letters.

Each page has one writer, and nobody writes two at once. Suggest the writer from what people have shown they know, and spread the pages, so that everyone builds part of the picture. A page is a task in the project record, with a date.

## Thinking a page through

Take the earliest page that is still missing and that nobody is writing, unless a check of the current stage needs a later one. If the project record already answers a page, leave it. Aim for about ten minutes, one question at a time:

1. **Their view first.** Ask what they think, and how sure they are, before you give a view or show anyone else's. Otherwise everyone repeats the first answer.
2. **Then challenge it.** Pick the two that matter most: What is nobody looking at? What would prove this wrong? Is there a simpler or cheaper way to the same result? What would a customer say to this?
3. **Then connect it.** Say if another record supports it or disagrees, and whose it is.
4. **End with a test:** the cheapest thing that would settle what is not known, with an owner and a date.

Give your own ideas after theirs, and say they are yours. Outside facts need a source and a date (`references/decisions.md`).

## Page format

File: `studies/idea-name/1-problem.md`.

```markdown
# [Idea name]: [page]

- **Date:** YYYY-MM-DD
- **By:** [name]
- **Answer:** [one or two sentences]
- **How sure:** high / medium / low
- **Known:** [facts, each with its record, or its source and date]
- **Not known:**
- **What would change our mind:**
- **Next test:** [what, who, by YYYY-MM-DD]

## Added by others
- YYYY-MM-DD, [name]: [their point, and what it changed, or why not]
```

```markdown
# [اسم الفكرة]: [الصفحة]

- **التاريخ:** YYYY-MM-DD
- **بواسطة:** [الاسم]
- **الإجابة:** [جملة أو جملتان]
- **درجة الثقة:** عالية / متوسطة / منخفضة
- **المعروف:** [حقائق، ولكل منها سجلها، أو مصدرها وتاريخها]
- **غير المعروف:**
- **ما قد يغيّر رأينا:**
- **الاختبار التالي:** [ماذا، ومن، قبل YYYY-MM-DD]

## إضافات الآخرين
- YYYY-MM-DD، [الاسم]: [الإضافة وما الذي غيّرته، أو لماذا لم تغيّر شيئاً]
```

A point added by someone else says "waiting for [writer]" / "بانتظار [الكاتب]" until the page's writer has answered it.

## Who thought of what

The project record keeps one list of the thoughts that shaped the idea, from pages, weekly messages and sessions. Add a line when someone brings a gap, a doubt, a solution, a cheaper way, a test or a link to something else, and agrees to share it.

- Write it under the name of whoever brought it, in their own terms. If two people built it, name both. If you suggested it and a member took it up, write their name and "(with Claude)" / "(مع Claude)".
- Fill in what became of it: `new`, `testing`, `used: [what changed]` or `dropped: [why]` (`جديدة`، `قيد الاختبار`، `استُخدمت: ...`، `تُركت: ...`). A dropped thought stays: it saves the next person from repeating it.
- Never count, score or rank people by it. If the members want it to matter for ownership, that is question 1 of their agreement.
