<p align="center">
  <a href="https://cole-brashear.github.io/demo-skill/media/demo-launch.mp4"><img src="media/demo-launch.gif" alt="Launch video: an inbox of identical grey pitches, then one that opens into a bright page for a pickle company, where typing a dish returns the right pickle and a first email" width="800"></a>
  <br>
  <a href="https://cole-brashear.github.io/demo-skill/media/demo-launch.mp4">Watch with sound</a> · <a href="https://cole-brashear.github.io/demo-skill/example/">Try the page from the video</a>
</p>

# Demo

A Claude skill that builds a small web page for one specific company, in that company's own look, with a working tool that fixes one problem they likely have.

It's for anyone pitching: job seekers, freelancers and founders. A resume or a cold email says you can help. A demo lets the reader try it.

## How it works

Type `/demo` and a company name. Claude then:

1. **Asks what you want:** a job, a client or a first customer, and who will open the page.
2. **Finds a real problem.** It reads the company's job posts, reviews, announcements and earnings calls, and brings back 2 or 3 ideas with the evidence. You pick one.
3. **Builds the first screen and stops.** You see it before anything else gets built.
4. **Finishes the page** and checks it at laptop, small-window and phone size.
5. **Helps you put it online and drafts the message.** You send it.

## An example

[Tangtown Pickles](https://cole-brashear.github.io/demo-skill/example/) is a made-up company hiring someone to call 30 restaurants a week. The demo takes a dish from a restaurant's menu and returns the pickle to pitch and a first email. The files are in [`example/`](example).

## Rules it follows

- **Nothing invented about the company.** Every claim has a source you can open.
- **Sample data is labeled as made up,** right on the page.
- **It's plainly your work.** The page says who built it, and never poses as an official page or collects anyone's data.
- **Nothing goes out without your yes.** Claude asks before it publishes the page, and you send the message yourself.

## Install

In a terminal, for Claude Code:

```bash
git clone https://github.com/Cole-Brashear/demo-skill.git && mkdir -p ~/.claude/skills && cp -R demo-skill/demo ~/.claude/skills/
```

Start a new session and type `/demo` with a company name.

Or download [`dist/demo.skill`](dist/demo.skill) and unzip it into `~/.claude/skills/`.

## What you need

- Claude Code
- Python 3, for the two checking scripts. They install nothing.
- Chrome, Edge, Brave or Chromium, for the screenshots
- Somewhere to host one page: your own site, or a free host

## Before you send one

You're using a company's logo, colors and photos in a page made for them. Keep it out of search results (the skill does this), share it by link, and take it down if they ask.

## License

[MIT](LICENSE). Use it, change it, share it. The two fonts in `example/assets/` have their own open license, included beside them.
