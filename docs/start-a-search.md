# Path 1: Start a search

Goal: one place for every company, and prep you write once and reuse.
Time: about 15 minutes to set up. Then a few minutes per company.

## Steps

1. **Make your copy.** On GitHub, click **Use this template** → **Create a new repository**. Set it to **Private**. Clone it.
2. **Fill in your standing lines.** Open [`prep/standing-lines.md`](../prep/standing-lines.md). Fill in every `[fill in]`. These are the answers you never want to give two different ways: years of experience, why you're looking, salary approach.
3. **Write your intro and two stories.** Fill in [`prep/intro.md`](../prep/intro.md). Copy [`prep/stories/_template.md`](../prep/stories/_template.md) twice, once per story. Two good stories cover most recruiter calls.
4. **Make a folder when a company replies.** Copy the example folder:
   ```bash
   cp -r data/companies/_example-stakeholder-health data/companies/<company>
   ```
   Use lowercase with dashes for `<company>`, like `magic-box-software`. Delete the example files you don't need, then fill in the `README.md`.
5. **Before each call, write a call sheet. After it, write notes.**
   - Call sheet: copy the shape in [`prep/call-sheet-format.md`](../prep/call-sheet-format.md). Keep it open during the call.
   - Notes: add a section to `data/companies/<company>/notes.md` the same day, while you still remember.

That's it. Only make a folder for a company that replies. Companies that never answer can stay rows in a spreadsheet, or in `data/tracker.csv` if you do [path 2](analyze-your-email.md).

## What goes where

| Thing | Where | Example |
|---|---|---|
| Your intro, stories, gap answer | `prep/` | [`prep/intro.md`](../prep/intro.md) |
| Facts you must keep consistent | `prep/standing-lines.md` | years, why leaving, salary approach |
| One company | `data/companies/<company>/` | [`_example-stakeholder-health/`](../data/companies/_example-stakeholder-health/) |
| The job description | `data/companies/<company>/jd.md` | Paste it in. Postings get taken down. |
| A call sheet | `data/companies/<company>/<company>-<round>-call-sheet.md` | [recruiter sheet](../data/companies/_example-stakeholder-health/stakeholder-health-recruiter-call-sheet.md) |
| Notes from every round | `data/companies/<company>/notes.md` | [notes](../data/companies/_example-stakeholder-health/notes.md) |

## Words you'll see

| Word | Means |
|---|---|
| Loop | All the interviews at one company, from first call to final answer |
| Call sheet | A one-page cheat sheet you keep open during a call |
| HM | Hiring manager, usually the person you'd report to |
| Take-home | A coding project you do on your own time, then discuss |
| Onsite / final | The last big round, often several interviews in one day (now usually on video) |
| Bar raiser | An interviewer from outside the team whose job is to keep the hiring bar high |
| JD | Job description |

## Round names you might see

Companies give rounds cute names. Under the name, it's almost always one of five things. The Stakeholder Health example uses three of these. The other two are here so you'll recognize them.

| They call it | What it really is | Prep |
|---|---|---|
| The Powerless Round | Live coding with **no AI and none of your usual tools** | Practice in a plain editor with autocomplete off. Talk while you type. |
| The Trials | A multi-part take-home | Read all the parts first. Timebox it. Write down what you'd do next. |
| Patrol | Live debugging or an on-call exercise: find the bug in a codebase you've never seen | Practice reading logs and stack traces out loud. |
| Library Session | System design with the team | Ask about scale and users first. Draw boxes. Name the tradeoffs. |
| Graduation | The final panel | Have one fresh story per interviewer. Bring questions for each. |

## Tips from a long search

- **Paste the job description into the folder** on the day you apply. Postings disappear.
- **What you said in round 1 is binding in round 3.** Read your notes before every call.
- **Write notes the same day.** Next week you won't remember who said what.
- **A recruiter saying "that sounds fine" is not a yes from the hiring manager.**
