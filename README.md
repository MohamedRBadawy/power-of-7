# Power of 7

**Two or three people, one real problem, one paying customer in 30 days.** These Claude skills keep a small team on that path, in Arabic and English, and write down only what helps it get there.

**How it goes:** one person sets it up (below), everyone takes 10 minutes to say what they bring, the team records one idea and talks to customers, and each member sends one short message a week. On day 30, if no customer has paid or committed, the team changes the idea, pauses it or stops it.

## Set up your team

One person, the **contact**, does this once. You need a Claude account with **Settings → Capabilities → Code execution and file creation** turned on. You do not need to know any code.

**This page is public. Never put profiles, your filled-in team settings or your review guide here, or in a copy (fork) of it.** Do not press the pencil button on this page: that makes a public copy. (In your own private repository the pencil is fine.)

### 1. Choose where records will live

- **Nowhere shared:** members send each other the files they choose to share. Skip to step 2.
- **GitHub (recommended):**
  1. Create a free account at github.com, then press **+ → New repository**. Name it, choose **Private**, turn on **Add README**, and create it.
  2. Under **Settings → Collaborators**, add each member when they join. Ask them for their exact username first: a wrong one lets a stranger in. They need their own free account, and must accept the invitation GitHub emails them.
- **Google Drive:** create a folder containing `members`, `contributions` and `projects`. Share it, when people join, with their own Google addresses only, never "Anyone with the link", and in the sharing settings turn off "Editors can change permissions and share". Keep the folder's link for step 2.

**Check it is private:** open its address in a private (incognito) browser window. You should get an error or a sign-in page, not your files. Check again whenever you change who has access.

### 2. Make your team's skill files

Start a new Claude chat and paste this, with the address of **this page** (not of your own repository) in the brackets. When Claude asks where records live, give it your repository's or folder's address:

> Download the code from [address of this page]. Ask me, one question at a time, for what `team.md` needs, and save my answers as `team.local.md`. Then run `python package.py team.local.md` and give me every file in `dist`, plus `team.local.md` and `review-guide-template.md`, to download.

If Claude cannot open the address, press **Code → Download ZIP** at the top of this page and attach that file to the chat.

You get five files ending in `.skill`. Candidates can read the settings in theirs (the shared space address is left out of it), so do not mention member names, open roles or private criteria. Keep `team.local.md` and the review guide on your own computer, not in the shared space: to change something later, attach it when you repeat this step, then send people the new files.

(If you use Python: copy `team.md` to `team.local.md`, fill it in, and run that same command.)

### 3. Install them

In Claude, open **Customize → Skills**, press **+ → Create skill → Upload a skill**, and choose a file. If you see **Plugins** in the sidebar instead, use **Plugins → Add → Upload plugin**. Repeat for each file. If Claude accepts only ZIP files, ask the chat from step 2 for `.zip` copies.

### 4. Start with yourself

Open a new chat and write "Start my discovery". After 10 minutes Claude gives you your own short profile as a file: download it. Then open another chat, attach it and write "Add my profile". Claude shows it to you, asks what may be shared, and tells you exactly how to put it in your shared space. If you see it there (or, with no shared space, have the file ready to send), everything works.

### 5. Bring in one or two people

Tell each person what problem you want to solve and why you thought of them. Then send `power-of-7-discovery.skill`, and nothing else yet, with this message:

> Install this file in Claude (a free account works): Customize → Skills → + → Create skill → Upload a skill, or Plugins → Add → Upload plugin if that is what you see. (If you cannot upload, first turn on Settings → Capabilities → Code execution and file creation.) Then open a new chat and write "Start my discovery". It takes about 10 minutes, and you can stop and come back. You get a profile, and it goes nowhere unless you send it to me.

> ثبّت هذا الملف في Claude (يكفي حساب مجاني): Customize ثم Skills ثم + ثم Create skill ثم Upload a skill، أو Plugins ثم Add ثم Upload plugin إن ظهرت لك. (إن لم تستطع الرفع، فعّل أولاً Settings ثم Capabilities ثم Code execution and file creation.) بعد ذلك افتح محادثة جديدة واكتب «ابدأ جلسة الاكتشاف». تستغرق الجلسة نحو 10 دقائق، ويمكنك التوقف والعودة لاحقاً. ستحصل على ملف تعريفي لا يُرسَل إلى أحد إلا إذا أرسلته إليّ بنفسك.

- **Someone you have already chosen** as a partner joins as soon as you have their profile.
- **Someone you do not know well yet** is a candidate: see "Reviewing a candidate" below first.

When they join, give them access to the shared space, then send the other four `.skill` files with this message:

> Welcome! Install these four files the same way as the first one. Then open a new chat, attach your profile and write "Add my profile".

> أهلاً بك! ثبّت هذه الملفات الأربعة بالطريقة نفسها. بعد ذلك افتح محادثة جديدة، وأرفق ملفك التعريفي، واكتب «ضيف ملفي للفريق».

With no shared space, members decide in "Add my profile" what to share, and send the result to the others themselves. Do not forward the profile someone sent you for joining.

## Your first 30 days

Everything happens in a Claude chat, in each member's own account. Claude gives you each record as a file and tells you where to put it, step by step, or saves it itself if you have connected Claude to your GitHub or Drive. (A connection can reach more than this team's files, so it is optional.) With no shared space, send each file to the other members.

1. **Record one idea.** Write "We have an idea". Start from a problem you know first-hand. Claude shows what the idea needs, who does what, and the best next move.
2. **Agree how you share ownership,** in writing, in the first week. In the idea's chat, write "Let's settle ownership" and Claude lists the questions. It will not help collect money before this is done.
3. **Talk to customers before building.**
4. **Once a week, each member** opens a chat and writes "My week", with what they did, what is next and how many hours it took. Claude turns it into a file for `contributions/`.
5. **When you want the whole picture,** write "Show the team map" or "Prepare the weekly session".
6. **On day 30,** if no customer has paid or committed, change the idea, pause it or stop it.

## The skills

| Skill | For | What it does | Say, for example |
|---|---|---|---|
| `power-of-7-discovery` | Everyone, first | 10 minutes for a short profile; a full conversation later for people who stay | "Start my discovery" / "ابدأ جلسة الاكتشاف" |
| `power-of-7-member` | Members | Takes the weekly message; keeps profiles, time and promises; starts another team | "My week" / "أسبوعي", "Add my profile" / "ضيف ملفي للفريق" |
| `power-of-7-project` | Members | Takes an idea through five stages to revenue: what it needs, who does what, and evidence checks | "We have an idea" / "عندنا فكرة" |
| `power-of-7-synthesis` | Members | Prepares the weekly session, then records decisions and promises | "Prepare the weekly session" / "حضّر الجلسة" |
| `power-of-7-map` | Members | One shared page: which customers paid, who does what, how strong the team is and what would strengthen it | "Show the team map" / "خريطة الفريق" |

The discovery is a conversation, not an assessment: the candidate gets no score or verdict, and nothing is sent unless they send it.

Three things hold everywhere:

- **Private until shared.** What a member tells Claude is only for them until they choose to share it with the team. Claude asks, and does not guess.
- **A best next move at every step,** with the reason, the cost and how sure it is. Big decisions are written down and reviewed later against what really happened.
- **Any size.** A team can start with one person. 7 is a direction, not a requirement: the map shows what is missing, and so who to add next.

## Starting another team

Any member can: they write "Start a new team" in Claude. Claude gives them a `team.md` for that team. They keep it at the top of the new team's private shared space, or attach it to a chat, and the same skills then work for that team. Nothing carries over from the first team unless they choose it.

## Reviewing a candidate

Fill in the `review-guide-template.md` you downloaded in step 2, on your own computer. Attach it with the candidate's profile in a new chat, and say "review this candidate". The guide and the review are for you alone: never put them in the shared space or send them to the candidate.

## What is recorded

The [documentation protocol](skills/power-of-7-member/references/protocol.md) says what is recorded, by whom and where. Anyone can have their profile removed at any time. On GitHub, a deleted file stays in the repository's history; the member skill explains what is left and how to clear it.

## License

MIT. See [LICENSE](LICENSE).
