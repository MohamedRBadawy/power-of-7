# Inviting someone

Four things, all sent by the contact, never by you: a **short message**, the person's **own page** with the full view of who invites them and of the idea, the public **join page** the message links to, and, once someone is accepted, a **start page**. Write each in the language of the person who gets it, and match how that person is addressed (in Arabic, feminine for a woman).

## Before you write it

0. **Gate 1 is open** (`gates.md`). If it is not, stop here and work on what is missing.
1. **The team repository,** only once the gate is open. If the team has none, offer to make it, as `sharing.md` says, even if they said "later" before; if it was explained already, one line is enough. They may still go on without it: the invitation does not need it, but accepting someone does.
2. **The join page.** If `team.md` has no "Join page", make it with them now (below). It takes about five minutes, once per team.
3. **Why this person.** Look at what the idea needs and what nobody covers. Then ask the contact, one question at a time: "What did you see them do?" and "May the message say what the problem is, in one line, or nothing about it?" What they would do first is already written, as item 16 of the gate: use it, do not ask again. If the answer would fit anyone ("smart", "hard-working"), ask once for an example. Use only what the contact says: never add praise or a skill you were not told about. If nothing links the person to a need, say so, and suggest asking them for one small thing instead (`people.md`).

## Their own page

What convinces a skilled person is seeing who asks, what is really known and what is not. So make `for-[name].html` before the message, as `people.md` and `data.md` say, from what gate 1 asked for: the six lines about the inviter, what the five study pages say with how sure each one is, what has been built, the need this person covers, the first task and its hours, and the plain answers on pay, ownership and customers. Weak points stay on it, said plainly: they are what makes the rest believable.

Go through every line with the contact and wait for a yes; anyone else working on the idea must agree to what it says about the idea. If the idea could be copied from it, say so: they can leave out the solution, or send the page only after the first talk. It is a private file for one person: never on the join page or at any public address.

## The message

Under 110 words, one per person: a different person gets a different reason, never the same text with another name. It says why them, what Power of 7 is and how to start, and ends with the link. It holds no other names, no address of the team repository, and nothing about the idea beyond what the contact chooses to say in the reason; the rest is on their own page, sent as a file with it. Leave out the line about the file if it is not sent.

> Hi [name], I'm building a small team and thought of you, because [what I saw you do]. That is what we need for [what they would do first].
>
> The attached page is only for you: who I am, what you would get, and what we know and don't know yet. Open it in your browser.
>
> We use Power of 7: two or three people take one real problem to a first paying customer in 30 days.
>
> If it interests you, follow the steps here, about 10 minutes. I see nothing unless you send it, and "no" is a fine answer.
>
> [inviter]
> [join page]

> أهلاً [الاسم]، بكوّن فريق صغير وفكرت فيك، عشان [حاجة شفتك بتعملها]. وده اللي محتاجينه في [أول حاجة هيعملها].
>
> الصفحة المرفقة ليك إنت بس: أنا مين، وهتستفيد إيه، وإيه اللي نعرفه وإيه اللي لسه منعرفوش. افتحها في المتصفح.
>
> بنشتغل بطريقة اسمها Power of 7: اتنين أو تلاتة ياخدوا مشكلة حقيقية واحدة لحد أول عميل يدفع، في 30 يوم.
>
> لو الموضوع يهمك، امشي على الخطوات اللي هنا، حوالي 10 دقايق. مش هشوف حاجة إلا لو بعتهالي، و«لأ» إجابة عادية جداً.
>
> [اسم صاحب الدعوة]
> [صفحة الانضمام]

Show it, let them change it, and give it as text to copy. Do not send it for them. When their profile arrives, gate 2 says what comes before accepting them.

## The join page

A small **public** repository with two files: a page in English and Arabic, and the discovery skill. It is separate from the team repository and from the public Power of 7 page. Both files are ready in `assets/join-page/`, made with this team's settings and this version of the skills. Give them as they are; do not write your own.

1. **Say what becomes public, and get a yes first.** Show the page and the discovery skill's `references/team.md`, and say plainly: "Anyone on the internet will be able to read [contact]'s name, the team's name and this description of the team." / "أي حد على الإنترنت هيقدر يقرا اسم [المسؤول] واسم الفريق والوصف ده." If the contact is someone else, that person must say yes to their own name. They can shorten the name or change the description first. Then change those same lines in both files (inside the `.skill`, they are in `references/team.md`), nothing else, and show them again; if you cannot run code here, make a new `power-of-7.zip` with step 1 on the public Power of 7 page.
2. **Check that nothing private is in it:** not the idea, not the team repository's address, no other names, nothing from "How we work". If the description gives away the idea, or would confuse someone invited to this idea, say so and suggest another sentence.
3. **They make it:** github.com → **+ → New repository**, a name such as `harbor-crew-join`, **Public**, create. Then **Add file → Upload files**, both files, **Commit changes**. With a connected GitHub tool you may do it, after a yes to the exact content, the name and "public".
4. **Check it:** open its address in a private (incognito) window. This one *should* open. Try the download link.
5. **Write the address** in `team.md`, on the line `- **Join page:** [address]`, adding the line under the contact if it is missing. The next time the skills are made, the page links straight to the file.

**Keep it current.** The page ends with its version. When the skills change, or the contact or the description, replace both files. The new ones come inside the new `power-of-7.zip`: "Give me the join page files". People who already used the old skill need not do it again. Show what changed, and ask for the yes again only if something public changed. If its version is older than the skills', say so before sending a new invitation.

**What an invited person never gets** before they are accepted: access to the team repository or its address, `power-of-7.zip`, or any skill except discovery.

## 2. The start page

Once someone is accepted, one address is enough: the private shared space. Its front page tells them everything. On GitHub that is the repository's `README.md`; on Drive, a file named `START-HERE`. The contact makes it once, and uploads the team's `power-of-7.zip` next to it (on GitHub: Add file → Upload files). Then for each new member: give access to that person only (GitHub: Settings → Collaborators → Add people, with their exact username; Drive: Share, with their own address), and send the address with "Welcome! Open this and follow the first page." With no shared space, send this page and `power-of-7.zip` instead.

```markdown
# [team]: start here

This page is only for members. Do not pass on its address.

1. **Add the skills, in one upload.** Download `power-of-7.zip`, next to this page (on GitHub: open it, then press the download button), and do not unzip it. In Claude, turn on Settings → Capabilities → Code execution and file creation. Then open Plugins on the left (or Customize → Plugins), press Add → Upload plugin, and choose the file.
2. **Say hello.** In a new chat, attach your profile and write "Start Power of 7". Claude shows you the next step.
3. **Once a week,** write "My week".

Skills version: [version]. Got a question? Ask [contact]. Everything recorded here can be read by every member, and you can remove what is yours at any time.
```

```markdown
# [الفريق]: ابدأ من هنا

هذه الصفحة للأعضاء فقط. لا ترسل عنوانها إلى أحد.

1. **أضف المهارات دفعة واحدة.** نزّل الملف `power-of-7.zip` الموجود بجانب هذه الصفحة (على GitHub: افتحه ثم اضغط زر التنزيل)، ولا تفك ضغطه. في Claude فعّل Settings ثم Capabilities ثم Code execution and file creation. بعد ذلك افتح Plugins من القائمة الجانبية (أو Customize ثم Plugins)، واضغط Add ثم Upload plugin، واختر الملف.
2. **ابدأ.** في محادثة جديدة، أرفق ملفك التعريفي واكتب «ابدأ Power of 7»، وسيعرض لك Claude الخطوة التالية.
3. **مرة كل أسبوع،** اكتب «أسبوعي».

إصدار المهارات: [الإصدار]. لديك سؤال؟ اسأل [المسؤول]. كل ما يُسجَّل هنا يمكن لكل الأعضاء قراءته، ويمكنك حذف ما يخصك في أي وقت.
```

**Another team:** never pass on this team's `power-of-7.zip`. It holds this team's settings and the address of its space. The new team makes its own: open the public Power of 7 page (their first contact has its address), and follow step 1 there with the new team's `team.md`. Until then, the people in the new team can attach that `team.md` to a chat.
