# Power of 7

**Two or three people, one real problem, one paying customer in 30 days.** These add-ons for Claude (called *skills*) help a small team think well together and stay on that path, in Arabic and English. What counts is not who works longest, but who spots the gap, finds the solution or sees a cheaper way.

You need a Claude account and about 30 minutes. You do not need to know any code. **Start alone. Everything is kept on your own computer, and nothing reaches anyone else until you say yes to it.**

**This page is public. Never write anything about your team here.**

## Set up

### 1. Make your team's files

1. In Claude, open **Settings → Capabilities** and turn on **Code execution and file creation**.
2. Copy the web address of this page from the top of your browser.
3. Start a new Claude chat and paste the text below. Replace `[address]`, brackets included, with the address you copied. You do not need to understand the rest; it is for Claude:

> Download the files from [address]. Ask me, one question at a time, for what `team.md` needs, and save my answers as `team.local.md`. If I am not sure where records will live, choose "none". Then run `python package.py team.local.md` and give me one file to download: `dist/power-of-7.zip`. Give it to me exactly as the script made it: do not make your own, and do not put the `.skill` files in a zip. If there is no `dist/power-of-7.zip`, or `python package.py --check dist/power-of-7.zip` does not say OK, tell me instead of making another file.

If Claude says it cannot open the address: on this page, press the green **Code** button, then **Download ZIP**, and attach that file to the chat.

Claude asks a few questions, then gives you **one file, `power-of-7.zip`**. It holds all the skills and your team's settings. Keep it, and do not open or unzip it. Leave your idea, members' names and private matters out of your answers: your name, the team's name and its description will be public once you invite someone.

### 2. Add it to Claude, in one upload

1. On the left side of Claude, open **Plugins**. If you see **Customize** instead, open that, then **Plugins**.
2. Press **Add** (or **New**), then **Upload plugin**.
3. Choose the `power-of-7.zip` Claude gave you in step 1, not the ZIP from the green **Code** button, and press **Upload**. All five skills are added together.

If you added Power of 7 before, remove the old version first, wherever it is: in **Plugins** and in **Skills**.

If it says **"No plugin manifest was found"**, it is the wrong file: an older version, the ZIP from the **Code** button, or one put together by hand. Ask the chat from step 1 for `dist/power-of-7.zip` as the script made it.

No **Upload plugin** there? See [adding the skills one by one](GUIDE.md#adding-the-skills-one-by-one).

### 3. Start

Open a new chat and write **"Start Power of 7"**. Claude first explains what this is and how it works, and gives you **your team's page**: what is known so far, the next steps and the questions still open. It is almost empty on the first day and fills up as you go. Then Claude helps you write a short profile, in about 10 minutes.

From here you can follow Claude. Claude does not carry anything over between chats, so when you open a new one, attach the files it is about.

## Your first 30 days

| When | Write to Claude | What happens |
|---|---|---|
| Day 1 | "Start Power of 7" | It explains how this works, makes your page and writes your profile with you |
| Day 1 | "We have an idea" | It asks about the problem, and shows what the idea needs and the next step |
| First days | "Let's study this idea" | One short page at a time. It asks what you think first, then challenges it |
| Before building anything | Talk to five people who have the problem | For example, ask three shop owners how they handle it today and what it costs them |
| At any stage | "What do we still have to write or discuss?" | The checks, documents and open questions of the stage you are in, and which to take first |
| When you need a hand | "Who could help us?" | It finds the one introduction that matters now. That person need not join |
| Before you need a partner | "Am I ready to invite someone?" | What is still missing about you and the idea, one item at a time. The gate stays closed until it is all there |
| When you need a partner | "Invite someone" | A page about you and the idea for that person, a short message, and a link to your join page. See below |
| In the first week with a partner | "Let's settle ownership" | It asks the questions one by one. It will not help collect money before you have agreed |
| Every week, each member | "My week" | What you did, what you noticed, what is next. A few short replies |
| Every week, one member | "Prepare the weekly session" | It puts everyone's thoughts side by side, with who could answer each |
| With more people or ideas | "Who should work on which idea?" | Two different mixes to choose from, with what each would lack |
| Any time, from day 1 | "Show the team page" | What you have so far, the next steps and the questions to answer. For each idea: its stage, the documents it needs and what is being discussed. Later also customers, what is built and full profiles. Never sample data |
| Before a second person joins | "Make our team repository" | It explains why you need one and helps you make it. See below |
| Any time | "What have I shared?" | What the team can read, and what is only on your computer |
| Day 30 | "Where are we?" | If nobody has paid or committed, change the idea, pause it or stop it |

In Arabic: «ابدأ Power of 7»، «عندنا فكرة»، «ندرس الفكرة»، «مين ممكن يساعدنا»، «اعزم حد»، «نتفق على الملكية»، «أسبوعي»، «حضّر الجلسة»، «صفحة الفريق»، «اعمل مستودع للفريق»، «أنا شاركت إيه»، «مين يشتغل على إيه»، «المشروع وصل فين».

## Your computer and the team

| On your computer | In the team repository |
|---|---|
| Everything you write with Claude, in a folder called `only-mine` | Only the texts you said yes to, one by one |
| Only you read it | Every member reads it |

The chats themselves stay in your own Claude account.

When there are two of you, neither can see what the other found. A **private GitHub repository**, an online folder only invited people can open, is the layer in the middle: one place for ideas, promises and decisions, who added what, and the same page for everyone. It costs a free account and about 10 minutes. Claude explains this right after your profile or your first idea, and again before you invite someone, and helps you make it. It is always a new, private one, never this public page.

Before anything goes there, Claude shows you the exact text and waits for your yes. A yes covers that text only. GitHub keeps old versions, so members can still open something you delete later.

## Gates: what must be ready first

Claude does not go past a closed gate, even if you ask. Your team's page shows each one and what is missing.

| Gate | Opens when it is written down |
|---|---|
| **Inviting someone** | **About you:** something you did that can be checked, why this problem and why you, what you put in, what they would get, paid or not, what you need them for. **About the idea:** a real case, your riskiest guess, and one short page each on the problem, how people cope today, customers, risks and the solution |
| **Accepting them** | Their profile, their questions answered, one small task done together, and your team's yes |
| **Moving to the next stage** | Three checks with evidence, and that stage's documents. Only a written decision by the team can open it early |
| **Taking money** | A written ownership agreement, when two or more people work on the idea |

The first gate takes about two hours, ten minutes at a time. Talking to people who have the problem never waits for a gate.

## Bringing someone in

Do these in order. **Do not give anyone access to your records before the last step.**

1. **Invite,** once the gate is open. Claude asks why this person, prepares **a page only for them** with the full view of you and the idea, and a short message in their language that ends with a link to your **join page**. You approve every line. On the join page they add one small skill, answer five questions in about 10 minutes, and get a short profile. You see it only if they send it to you. The first time, Claude helps you make that page: it is public, it holds your name and the team's description, and never your idea.
2. **Talk.** Answer their questions. Write "What may a new person see?" to add more to their page, such as who they would work with, as each member agreed.
3. **Try one small task together,** for a week or two. Skip this with someone you already work with.
4. **Welcome them as a member.** Write "Make our start page". Claude gives you a page that tells them what to install and what to say, and you send it with `power-of-7.zip`, by email or in a chat, like any other file. They upload that one file, once.

Make the [team repository](GUIDE.md#the-team-repository) before you invite anyone. **Never send `power-of-7.zip` to someone you have not accepted:** it can hold the address of your team repository.

## What you can count on

- **Private until shared.** What you write is saved on your computer first. The team sees it only after your yes to that exact text.
- **No scores.** Nobody is ranked: not people who might join, not members.
- **Always a next step,** with the reason, the cost and how sure it is.
- **The right model.** Claude says when a step deserves a stronger model. You switch it yourself, next to the send button.
- **Any size.** One person can start. 7 is a direction, not a requirement.

More in the [guide](GUIDE.md): the team repository, starting another team, changing how the skills work, reviewing someone you do not know, and what is recorded.

## License

MIT. See [LICENSE](LICENSE).
