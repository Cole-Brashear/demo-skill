---
name: demo
description: Builds a small web page for one specific company, in that company's own look, with a working tool that fixes one problem they likely have. For winning a job, a client or a first customer. Use when the user says "/demo", "make a demo for <company>", "build something to send this founder", "help me stand out for this job", or wants to pitch a company by showing instead of telling.
argument-hint: <company> [what you want from them]
---

# Demo

A demo is a page built for one company. It looks like their world, names one problem they probably have, and lets them use a small tool that fixes it. A resume or a cold pitch claims you can help. A demo lets the reader try it.

The model: a job seeker saw that a consumer brand was hiring people to launch new product categories, and that each launch starts with finding suppliers. The demo said "Type a product. Get ranked suppliers and a first email." and it worked right there on the page.

## Rules

- **Nothing invented about the company.** Every claim about them has a source the user can open. Problems are "likely", because an outsider can't know.
- **Sample data is made up and says so on the page.** Never use real customer data, and never put invented numbers next to a real person or business.
- **Plainly the user's work.** "Built by [name]" is on the page. It borrows the company's look but never poses as an official page, and never has a login, a payment form or anything that collects visitors' data.
- **The user sends it.** Never send a message, publish the page or spend money without a clear yes to that step.
- **Everything about the user is true.** Ask; don't inflate.

## Steps

### 1. Get the goal

Ask for whatever is missing from this list, in one message:

- the company, and who there will open the page
- what the user wants: a job, a client, a first customer
- for a client or customer, what they'd be paid to do or sell
- one or two true things about the user
- how they want replies: an email address to show on the page, or just an answer to the message

Then ask whether someone close to the decision can be reached. If the only way in is a general inbox, say a demo probably won't be seen, and suggest finding a person first.

### 2. Find the problem

Follow `references/research.md`. Come back with 2-3 ideas, each with the problem, the evidence, and what the tool does in one sentence. Recommend one. The user picks.

Then start `BRIEF.md`, your notes for the build: the goal, who will open the page, the page in one sentence, each claim with its link, the closest thing the company already has, their colors, where each image came from, and which files to upload.

### 3. Collect their look

From the company's own site: 2-4 colors as hex values read from the page, the type style, the logo, and photos worth using. Look past the homepage: industry, customer and product pages often hold the best photos, and problems and client stories the tool can cite.

Save images in `assets/` and note where each came from in `BRIEF.md`. Check the logo on your own background: a white version disappears on white. If their font is commercial, use a similar free one.

### 4. Build the first screen, then stop

The tool should work with one example. Leave the other sections until the user says yes.

**The one-look test:** someone seeing the first screen cold can say what the tool does, who it's for and when they'd use it.

- Fails: "At cost starts with the supplier." It sounds good and says nothing about the tool.
- Passes: "Type a product. Get ranked suppliers and a first email."

Name what they get, not what you call it. "Get your first-call sheet" needs explaining; "Get who to ask for and what to say" doesn't.

Take the screenshots:

```bash
python3 <skill-dir>/scripts/shot.py <folder>
```

The grey strip beside the phone picture isn't part of the page.

Show the user a screenshot and one plain sentence on what the tool does. If the sentence says something the screen doesn't, fix the screen. Ask two things: does this work, and is anything here more than you'd read? Get a yes before building more. This is the step that saves the most rework.

### 5. Build the rest

Follow `references/page.md`.

### 6. Check it

```bash
python3 <skill-dir>/scripts/check.py <folder>
python3 <skill-dir>/scripts/shot.py <folder> --full
```

`shot.py` counts the words on the page, the tool's result included. Over 200, cut. Then look at every screenshot. The small window is where side-by-side layouts get squeezed, and "the data is made up" should be visible on the first screen. Open every link `check.py` lists and find the claim on that page. Then use the demo like the reader will: open it at 1440x900, 1100x800 and 390x844, click everything, and type something unexpected into the tool. The screenshots only show the page before anyone touches it. Fix what's off and give the user the local file to try.

### 7. Send it

Follow `references/send.md` to put it online and draft the message.
