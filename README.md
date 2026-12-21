# Power of 7

A Claude skill that runs a 45 to 60 minute self-discovery conversation with someone who wants to join a team, in Arabic or English. It produces a short profile of what they have built, how they think, what they bring and what they need.

It is a conversation, not an assessment: the candidate gets no score or verdict, and nothing is sent unless they send it.

## Set up for your team

1. Copy `skills/power-of-7-discovery/references/team.md` to a file outside this repo, or to `team.local.md`, and fill it in.
2. Build the skill with your settings:

   ```
   python package.py team.local.md
   ```

3. Upload `dist/power-of-7-discovery.skill` wherever you manage your skills in Claude, and give the same file to candidates.

## Reviewing profiles

Fill in a private copy of `review-guide-template.md` with your members and open roles. Attach it, with the candidate's profile, in a new chat.

## What candidates can see

Everything inside the `.skill` file, including your team settings. Keep member details and selection criteria in your private review guide.

## License

MIT. See [LICENSE](LICENSE).
