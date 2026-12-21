# Power of 7

Claude skills that take a small team from meeting a new member to earning revenue from an idea, in Arabic and English.

| Skill | For | What it does | Say, for example |
|---|---|---|---|
| `power-of-7-discovery` | Candidates | A 45 to 60 minute conversation that ends in a profile | "Start my discovery" / "ابدأ جلسة الاكتشاف" |
| `power-of-7-member` | Members | Starts a new team; records profiles, contributions and sessions; tracks each member's time and promises for them | "Start a new team" / "ابدأ فريق جديد" |
| `power-of-7-project` | Members | Takes an idea through five stages to revenue: what it needs, who does what, and evidence checks | "We have an idea" / "عندنا فكرة" |
| `power-of-7-synthesis` | Members | Prepares the weekly session, then records decisions and promises | "Prepare the weekly session" / "حضّر الجلسة" |
| `power-of-7-map` | Members | One shared page showing the whole team, how strong it is and what would strengthen it | "Show the team map" / "خريطة الفريق" |

The discovery is a conversation, not an assessment: the candidate gets no score or verdict, and nothing is sent unless they send it.

Three things hold everywhere:

- **Private until shared.** What a member tells Claude is only for them until they choose to share it with the team. Claude asks, and does not guess.
- **A best next move at every step,** with the reason, the cost and how sure it is. Big decisions are written down and reviewed later against what really happened.
- **Any size.** A team can start with one person. 7 is a direction, not a requirement: the map shows what is missing, and so who to add next.

## Set up your team

One person, the **contact**, does this once. You need a Claude account with **Settings → Capabilities → Code execution and file creation** turned on. You do not need to know any code.

**This page is public. Never put profiles, your filled-in team settings or your review guide here, or in a copy (fork) of it.** Do not fill in files with the pencil button on this site: that makes a public copy.

### 1. Choose where records will live

- **Nowhere shared:** members send files to you, and you send each one on to the other members. Skip to step 2.
- **GitHub (recommended):**
  1. Create a free account at github.com, then press **+ → New repository**. Name it, choose **Private**, turn on **Add README**, and create it.
  2. Press **Add file → Create new file**, type `members/README.md` as the name, write a word in it and press **Commit changes**. Do the same for `contributions/README.md`, `sessions/README.md`, `projects/README.md` and `decisions/README.md`. This creates the five folders.
  3. Under **Settings → Collaborators**, add each accepted member. They need their own free account, and must accept the invitation GitHub emails them.
- **Google Drive:** create a folder containing `members`, `contributions`, `sessions`, `projects` and `decisions`. Share it with named people only, never "Anyone with the link", and in the sharing settings turn off "Editors can change permissions and share". Keep the folder's link for step 2.

**Check it is private:** open its address in a private (incognito) browser window. You should get an error or a sign-in page, not your files. Check again whenever you change who has access.

### 2. Make your team's skill files

Start a new Claude chat and paste this, with the address of this page in the brackets:

> Download the code from [address of this page]. Ask me, one question at a time, for what `team.md` needs, and save my answers as `team.local.md`. Then run `python package.py team.local.md` and give me every file in `dist`, plus `team.local.md` and `review-guide-template.md`, to download.

If Claude cannot open the address, press **Code → Download ZIP** at the top of this page and attach that file to the chat.

You get five files ending in `.skill`. Candidates can read the settings in theirs (the shared space address is left out of it), so do not mention member names, open roles or private criteria. Keep `team.local.md` on your own computer: to change something later, attach it when you repeat this step, then send people the new files.

(If you use Python: copy `team.md` to `team.local.md`, fill it in, and run that same command.)

### 3. Install them

In Claude, open **Customize → Skills**, press **+ → Create skill → Upload a skill**, and choose a file. If you see **Plugins** in the sidebar instead, use **Plugins → Add → Upload plugin**. Repeat for each file. If Claude accepts only ZIP files, ask the chat from step 2 for `.zip` copies.

### 4. Hand them out

- **To a candidate**, send `power-of-7-discovery.skill` only, with this message:

  > Install this file in Claude (a free account works): Customize → Skills → + → Create skill → Upload a skill, or Plugins → Add → Upload plugin if that is what you see. (If you cannot upload, first turn on Settings → Capabilities → Code execution and file creation.) Then open a new chat and write "Start my discovery". It takes 45 to 60 minutes, and you can stop and come back. You get a profile, and it goes nowhere unless you send it to me.

  > ثبّت هذا الملف في Claude (يكفي حساب مجاني): Customize ثم Skills ثم + ثم Create skill ثم Upload a skill، أو Plugins ثم Add ثم Upload plugin إن ظهرت لك. (إن لم تستطع الرفع، فعّل أولاً Settings ثم Capabilities ثم Code execution and file creation.) بعد ذلك افتح محادثة جديدة واكتب «ابدأ جلسة الاكتشاف». تستغرق الجلسة من 45 إلى 60 دقيقة، ويمكنك التوقف والعودة لاحقاً. ستحصل على ملف تعريفي لا يُرسَل إلى أحد إلا إذا أرسلته إليّ بنفسك.

- **To someone you accept**, give access to the shared space, then send the other four files with this message:

  > Welcome! Install these four files the same way as the first one. Then open a new chat, attach your profile and write "Add my profile".

  > أهلاً بك! ثبّت هذه الملفات الأربعة بالطريقة نفسها. بعد ذلك افتح محادثة جديدة، وأرفق ملفك التعريفي، واكتب «ضيف ملفي للفريق».

It works when the first member's profile appears in `members/`, or reaches you if you have no shared space.

## Starting another team

Any member can. They write "Start a new team" in Claude and answer a few questions; Claude gives them a `team.md` for that team. They keep it at the top of the new team's private shared space, or attach it to a chat, and the same skills then work for that team. Nothing carries over from the first team unless they choose it.

## Reviewing a candidate

Fill in the `review-guide-template.md` you downloaded in step 2, on your own computer. Attach it with the candidate's profile in a new chat, and say "review this candidate". The guide and the review are for you alone: never put them in the shared space or send them to the candidate.

## Using it as a team

Members say what they want in their own words; the table at the top has examples. If Claude has no connection to your shared space, it gives each record as a file and says where to put it.

The [documentation protocol](skills/power-of-7-member/references/protocol.md) says what is recorded, by whom and where. Anyone can have their profile removed at any time. On GitHub, a deleted file stays in the repository's history; the member skill explains what is left and how to clear it.

## License

MIT. See [LICENSE](LICENSE).
