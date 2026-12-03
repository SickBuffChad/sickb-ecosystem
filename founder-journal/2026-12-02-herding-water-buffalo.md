# Herding Water Buffalo: A Day in the Life of SickB Chad

*Founder journal | December 2, 2026 | Chad*

What a day. I'm kind of all over the place today. I guess that's the problem with herding water buffalo. 55555

I've got three windows open, three different AI sessions working with me, and three entirely different things going on that somehow all lead back to the same project.

## Window One: Giving ChadBot More Leash

ChadBot needs more fuel and a little more freedom. But before I give him more leash, I need better visibility into what he's doing with it.

So I've been dusting off the old admin panel, rebuilding parts of it and putting things in place that will eventually be important for the DAO.

The first ChadBot admin section is now in review. I'll be able to see what he's doing, what he's remembering, why he's skipping certain actions, how much of his daily allowance he's using and whether his brain and backups are healthy.

The next step is giving myself more control over his settings without having to change code and redeploy the website every time I want him to do something differently.

Then there's his meme bank, his knowledge base and the other ideas we've been throwing around.

I'm trying to give this buffalo some independence while still being able to keep him out of trouble. Easier said than done.

There is a bigger purpose behind rebuilding the admin panel, though. Eventually, if the community is going to assume responsibility for parts of SickB, there needs to be a way for people to manage the ecosystem without needing to understand every line of code or have direct access to the underlying infrastructure.

I'm starting to put those pieces in place.

## Window Two: Engineering, Receipts and the Road Ahead

In another window, I'm working on the public SickB engineering repository.

This started as part of preparing my application for the Arbitrum mentorship program, but it has grown into something I believe is equally important regardless of what comes from that application.

I'm documenting what I've built, how it works, what went wrong along the way, how I fixed it and what still needs work.

Today, I finished publishing the supporting evidence from the November 9 recovery of SickB Chain's parent-chain batch backlog.

For roughly 55 days, SickB Chain continued producing blocks while batch publication to Arbitrum One had stalled. Recovering that backlog was one of the more significant engineering challenges I've faced building SickB.

Today, we went back through the original recovery data, transaction receipts and calldata.

- 16 successful production batch submissions.
- 195,861 messages accounted for in the recovered batch sequence.
- 17 of 17 accumulator comparisons matched.
- Seven minutes and 30 seconds between the first and final recovery batch inclusions on Arbitrum One.

We even corrected my original message count by ONE.

That's how particular I'm getting about this stuff. 55555

The transaction hashes, supporting calculations and remaining verification work are documented publicly. I'm not claiming a complete independent audit of the chain. I'm providing the evidence so other engineers can examine the work themselves.

**Don't take my word for it. The receipts are there.**

I'm also updating the engineering roadmap. Monitoring, batch publication reliability, bridge collateral reconciliation, Vault security, Android readiness, mobile wallet improvements and trading bot reporting are all on my list.

Building new shit is fun. Making sure everything I've already built continues to work reliably is equally important.

I'm approaching the two-year mark of this project, and I want SickB to get to a point where somebody other than me can understand the architecture, independently verify the engineering and potentially contribute to its future.

Public engineering repository:

[https://github.com/SickBuffChad/sickb-ecosystem](https://github.com/SickBuffChad/sickb-ecosystem)

The Arbitrum mentorship application has been submitted. Whatever comes of it, the engineering continues.

## Window Three: Telling the SickB Story

And then there's the whitepaper.

I've decided to take on what will probably become a much bigger writing project than I originally intended.

The historical whitepaper was an impressive undertaking, and I appreciate the work that went into it. But it was written before mainnet, largely from the perspective of somebody watching me build and listening to me explain what I wanted to accomplish.

There is a lot that happened underneath the hood that wasn't captured in those pages. There are also technical claims that need to be examined, supported with evidence or corrected.

And then there's everything that has happened since.

When you're actually building something, you encounter problems that weren't part of your original plan. You figure out a solution, and sometimes that solution becomes something much bigger.

Take the SickB Vault, for example.

Had I not experienced the frustrations I did with mobile wallets and device access, would I have gone down the road of building the Vault architecture we have today?

Probably not.

I didn't sit down in January 2025 with a complete architectural plan for everything you see at SickB.io today. Hell, I was trying to deploy a meme token.

The ideas evolved as I learned what was possible, and the technology evolved as I ran into problems that needed solving.

I think that's a story worth telling.

So I'm planning to go through the history chapter by chapter, with AI acting as an interviewer, researcher and editor.

I'll probably sit there with a microphone, read a question and ramble on for twenty minutes about something that happened a year and a half ago. Anyone who's spent enough time talking to me knows how that will go. 55555

We'll dig through old Telegram conversations, development records, GitHub commits and blockchain transactions. Where I make a technical claim, we'll find the evidence. Where I tell a story from memory, we'll distinguish that from what can be independently verified.

But where does the SickB story actually begin?

January 9, 2025, when I created that first Telegram group and I was the only damn person in it?

Hell, we could go back to somewhere around 2016 or 2017, when I remember lying in bed looking at Ethereum on my phone for the first time. I remember it being something like 60 or 70 bucks, with only a handful of cryptocurrencies on my screen.

Damn, I wish I had put everything I had into it at the time. 55555

But seriously, if people still struggle to understand crypto today, imagine what it was like back then. I've always been cautious, and you should be too.

Around that period, I was also building my own crypto mining rig with three or four GPUs and a wooden frame I put together myself.

I've always been a DIY guy at heart.

Maybe the story needs to go back even further than that. There are things from my own life and career that shaped how I entered crypto, how I approach technical problems and how I've handled the responsibilities of being a founder and developer.

I've never really told that whole story.

Part biography, part engineering documentation, part history of Sick Buffalo.

Written from my perspective as the guy who actually built it.

I have no idea how many pages it will end up being, and I don't particularly care. I want it to be factual, interesting, supported by evidence and something that I can stand behind.

If it's going to become a *historical document*, ahem, then we might as well get the history right.

## Three Windows. One Buffalo Herd.

The funny thing is, none of these three things are really separate.

The admin panel is about managing what I've built and preparing for future governance.

The engineering repository is about documenting what I've built and allowing others to verify it.

The new whitepaper is about explaining why I built it, how it evolved and where I still hope to take it.

Years ago, I was screwing together a wooden frame for a mining rig. Nearly two years ago, I was figuring out how to deploy a meme token.

Today, I'm operating blockchain infrastructure, developing applications, investigating wallet software, building AI systems, preparing engineering evidence and apparently contemplating writing a book.

Somewhere in all of this, I'm still trying to get a water buffalo to behave.

And he still wants his damn bar.

55555

Still building.

Chad

---

### Archival references

The article above preserves the founder's account as of December 2, 2026. Personal recollections and plans are not independently verified findings or delivery commitments.

- [Batch recovery evidence, PR #5](https://github.com/SickBuffChad/sickb-ecosystem/pull/5) (merged).
- [Batch recovery engineering report](../docs/batch-posting-recovery-2026-11-09.md).
- [Engineering roadmap update, PR #6](https://github.com/SickBuffChad/sickb-ecosystem/pull/6) (draft at the time of this entry).
- [Founder journal index](README.md).
