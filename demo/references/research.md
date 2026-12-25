# Finding the problem

The best evidence is what the company already says in public.

1. **Every open job, not only the one the user wants.** Four support openings say support is behind. A posting often names the first project outright. That is the strongest source there is. Careers pages often load their jobs by script, so a plain fetch can miss them. Many companies have a public feed, so try the company name and its variants (`acme`, `acmeinc`, `Acme%20Inc`):
   - Ashby: `https://api.ashbyhq.com/posting-api/job-board/<name>`
   - Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<name>/jobs?content=true`
   - Lever: `https://api.lever.co/v0/postings/<name>?mode=json`
2. **Customer reviews and app-store complaints** that repeat.
3. **Their product.** Try the signup, checkout or booking and note where it's slow.
4. **What they announced:** new markets, funding, launches. Each creates work someone now has to do.
5. **For a public company, the latest earnings call.** Leaders say what they're changing and why. Read the transcript, not a summary. This matters most for a large company, whose postings can sit in a separate hiring system that's hard to read in full.

Open every source and find the quote on the page itself. A search result's summary isn't a source. If the page won't open, look for another one, and leave the claim off the demo until you have it.

Write each problem as: what's likely slow or painful, the evidence with a link, and who there feels it.

"They're hiring four support reps and reviews mention slow replies" is evidence. "Companies like this struggle with efficiency" isn't. If there's no evidence, say so and don't build.

## Turning a problem into a tool

Pick the one that:

- **does one job**, described in a sentence without "and" more than once
- **doesn't already exist** in something they offer; read every product page, because a posting can describe work their product already does, and name the closest thing they have with each idea
- **shows a result in seconds**, on the page, without an account
- **works with sample data**, so nothing private is needed
- **uses a skill the user wants to be known for**
- **the reader would recognize** as something they did by hand last week

Shapes that work: type something and get a ranked list; paste a message and get a sorted, drafted reply; pick a place and see where to go first; drop in a pile of applications and see the top ten with reasons.

Skip chatbots, general dashboards and redesigns of their website. They're common, and a redesign criticizes the reader's work.
