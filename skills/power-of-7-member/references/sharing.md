# From my computer to the team

There are two places, and one door between them that only the member opens.

| | On my computer | The team repository |
|---|---|---|
| Who reads it | Only me | Every member |
| What is in it | Everything I write with Claude: drafts, notes, full profile, doubts | Only the exact texts I said yes to |
| How it gets there | Always, first | One file at a time, after my yes |
| Who can remove it | Me, at any time | Me, for my own records; old versions stay in its history |

The team repository is a **private GitHub repository**, or a Google Drive folder if the team prefers. In `team.md` it is called the shared space.

## On the computer

One folder per team:

```
Power of 7 - [team name in Latin letters]/
  only-mine/       everything starts here, and stays here unless I say yes
  shared/          exact copies of what I shared, in the same folders as the repository
  team.md
  team-map.html
```

- **Where a file is says whether it was shared.** So "what have I shared?" is answered by looking in `shared/`.
- Save every record in `only-mine/` first, under the name `protocol.md` gives it, for example `only-mine/projects/clinic-reminders.md`. A profile that came as `power-of-7-profile-sara-adel.md` is saved as `only-mine/members/sara-adel.md`.
- If you can work in a folder on their computer, ask once which one, and save there. If you cannot, as in most chats on the web, give the file and say which folder to put it in. Never say it is saved on their computer unless you saved it.
- Do not put this folder inside the repository's folder, or in one that others can open. Upload chosen files, never the whole folder.
- Do not open another member's `only-mine/`, even if you can reach it.

## Sharing something with the team

The answer is "no" until they say yes. Do this for every record, and again when it changes:

1. **Save it on their computer first.** Nothing is written directly in the repository.
2. **Offer once, when it is ready** and there is someone to share it with: "Share this with the team, or keep it only on your computer?" / "نشاركها مع الفريق، ولا تفضل على جهازك إنت بس؟" If it stays, go on without asking why.
3. **Show exactly what would go:** the full text, the file's name, and who can read it. They can take lines out; the full version stays in `only-mine/`, and in the shared copy of a profile an emptied field says "Not covered" / "لم يُناقش", so nobody can tell that something was removed. The first time, put everything they need to know in this one message: who can read it, that GitHub keeps old versions, so members can still open something deleted later, and, for a profile, that newcomers will see nothing of it and every line will be on the team page, unless they choose otherwise. Then one yes covers it all.
4. **Wait for a clear yes to that text.** Silence, "ok, go on", a yes to something else, a yes from last week or a yes from another member does not count, and neither does the contact's. "Share everything" gets a list of the files and what is in each, and one yes to that list. If they change the text, ask again.
5. **Check the repository is private,** as `protocol.md` says.
6. **Put it there.** With a connected tool, write only that file. Without one, give them the steps below.
7. **Confirm and keep a copy.** Say it is shared only when the tool confirms it or they can see it there. Then put the exact text in `shared/`, and refresh the team page.

End a long conversation with one line: what was shared, and what is only on their computer.

**Taking something back:** delete it in the repository and in `shared/`, keep it in `only-mine/` if they want it, and say what is left in the history. **Reading what others shared:** read it from the repository, newest version first. It is the only thing members see of each other's work.

**Someone who is not a member yet** gets nothing this way, even if a member says "share everything with them": `people.md` says what they may see at each step.

**Without a repository,** the same steps hold, except the private check: the member sends the file themselves, to the named people only, not to a group or a link others can open.

## Why the team needs a repository

Raise this yourself with the first member, right after the first thing you record with them, their profile or their idea, and again before anyone is invited. They should never have to ask whether it exists: if they do, say plainly that it does not exist yet, and offer it. Explain before you offer:

> **Everything we wrote is only on your computer.** That is right for what is private. But once there are two of you, neither can see what the other found, and each Claude knows half the story.
>
> **A private GitHub repository is the middle layer:** an online folder that only people you invite can open. It is a new one, for this team only, not the public Power of 7 page or a copy of it. Each member keeps their own files, and puts there only what they said yes to.
>
> **What it gives you:** one place for the ideas, promises and decisions · who added what, and when · the same page for everyone · a new member can catch up alone · nothing is lost if a computer breaks.
>
> **What it costs:** a free GitHub account for each member and about 10 minutes. It also keeps old versions, so members can still open something deleted.
>
> **My suggestion:** before the second person joins. Create it now, or later?

> **كل اللي كتبناه موجود على جهازك إنت بس.** وده الصح للحاجات الخاصة. لكن لما تبقوا اتنين، محدش فيكم هيشوف التاني وصل لإيه، وكل Claude هيبقى عارف نص الحكاية.
>
> **مستودع خاص على GitHub هو الطبقة اللي في النص:** فولدر أونلاين محدش يفتحه غير اللي تعزمه. بنعمل واحد جديد للفريق ده بس، مش صفحة Power of 7 العامة ولا نسخة منها. كل عضو بيحتفظ بملفاته عنده، وبيحط هناك بس اللي وافق عليه.
>
> **هيفيدكم في إيه؟** مكان واحد للأفكار والتعهدات والقرارات · مين أضاف إيه وإمتى · نفس الصفحة قدام الكل · العضو الجديد يفهم اللي فات لوحده · مفيش حاجة تضيع لو جهاز عطل.
>
> **هيكلفكم إيه؟** حساب GitHub مجاني لكل عضو وحوالي 10 دقايق. وكمان بيحتفظ بالنسخ القديمة، يعني الأعضاء يقدروا يفتحوا حاجة اتمسحت.
>
> **اقتراحي:** قبل ما الشخص التاني ينضم. نعمله دلوقتي ولا بعدين؟

If someone is joining soon, suggest "now" instead. "Later" is a fine answer: put it in the page's next steps, and do not ask again until they want to invite someone. If the answer is unclear ("ok, go on"), ask once which of the two they mean; if it is still unclear, take it as "later".

## Making it

This is a **new** repository for this team. It is never the public Power of 7 page, a copy (fork) of it, or a repository that already holds something else. One team, one repository. The contact makes it:

1. Create a free account at github.com, then **+ → New repository**.
2. Name it, for example `harbor-crew-team`, choose **Private**, turn on **Add README**, and create it. The name should not give the idea away.
3. Check it is private, as `protocol.md` says. Do nothing else until this is clear.
4. Put its address in `team.md` (Type: `github`, Location: the address) and give them the new file, to replace the old one and attach in new chats until they make `power-of-7.zip` again with it.
5. Go through what is in `only-mine/`, one file at a time, with the steps above: `team.md`, their profile, the idea. Then add the team page, built from those only.
6. When someone is accepted, add the start page and give them access, as `invite.md` says.

With a connected GitHub tool you may create it, after they say yes to the name and to "private". Read back that it is private before you write anything.

**Adding a file by hand on GitHub:** accept the emailed invitation first and sign in. Open the team repository, choose "Add file" → "Create new file", type the full path such as `contributions/2026-01-31-sara-pricing-sheet.md` as the name, paste the text, then press "Commit changes". If the page or button is missing, they are not signed in, have not accepted the invitation, or were not invited: check in that order. **To change one:** open it, press the pencil, replace the text and commit.

**On Drive:** open the shared folder, then the right subfolder, and upload the file. To change one, upload the new version under the same name and choose to replace it.
