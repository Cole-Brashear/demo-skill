# Building the page

One `index.html` with its styles, script and assets beside it. No build step, no backend, no live AI calls: the tool is scripted, so it can't break, cost money or say something odd in front of the reader.

## Length

**Keep the whole page under 200 words, the tool's result included.** The reader gives it seconds. Most extra words hide in the result: a reason under every line, or an email that repeats the list above it. Show each thing once. If the tool writes an email, put it behind the Copy button.

## Order

1. **First screen: the working tool**, in their colors and type, under one line saying what it does. It's already filled in with a realistic example, so it looks alive before anyone touches it. The reader can change the input and see a different result. The tool appears once on the page, here.
2. **The problem.** One line in their terms, with the evidence: "You're hiring for three new categories. Each one starts with this search."
3. **The close.** What the user built, their name, one ask, one way to reply.

## Making the tool feel real

- Change the result when the input changes. Prepare 3-5 inputs that fit their business, and answer anything else sensibly, for example with a clearly labelled general example. If people paste their own text, use simple rules that work on anything, try them on messy text, and say on the page how it works.
- When the input changes, dim the old result until they run it again, so it never looks current when it isn't.
- Show why, not only what, in a few words: "ranked first: certified, smallest first order".
- End in something usable, like a drafted email with a Copy button.
- Label it once, clearly: "Demo. The data is made up."
- If the tool gives advice or cites the company, say on the page which parts come from a source and which you wrote. A small line at the bottom is enough.

## Look

- Theirs, not a template. Take one real thing from their world (a receipt, a price tag, a packing slip, a score sheet) and let it shape the page.
- Pictures before words. One heading and one short line per section.
- One memorable moment, and it should be the tool working. Scroll effects that delay it hurt.
- Every element needs a use to the reader, or cut it.

## Must work

- On a phone, since links in email get opened there. No sideways scrolling, and inputs at 16px or larger.
- On a phone, jump straight to the result after they submit, with no smooth scrolling, which sometimes doesn't move at all. Otherwise it changes below the screen and the tool looks broken.
- With a keyboard, and with reduced motion turned on.
- With JavaScript slow: the first screen's text is in the HTML, and so is the first example's result.
- `<meta name="robots" content="noindex">`, so it stays out of search results.
