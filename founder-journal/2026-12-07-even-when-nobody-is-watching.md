# Even When Nobody Is Watching

**Founder's Journal | December 7, 2026**

**December 8, 2026 safety update:** Windows Node Runner 0.1.0 is experimental and is not recommended for new installations. Review found incomplete Windows drive isolation and unsafe removal of unrecorded files. If you already installed 0.1.0, do not run its uninstaller or rerun the installer; contact SickB engineering for version-specific guidance. Version 0.1.1 is a private test candidate cleared only for a disposable Windows lab. Native Windows acceptance is pending.

[Current engineering status](../docs/node-runner-status-2026-12-08.md). The dated entry below is retained as a historical record; the original invitation is withdrawn.

Tonight I released the first community installer for SickB Chain.

I have been working on this for several days with ChatGPT, Claude Code, Claude and Codex. I wanted to take what I had running on my own machines and make it something another person could install without knowing how to run a blockchain node. That was a lot harder than getting it to run for myself.

I uninstalled the earlier community build on my laptop and went through the same installation process I am asking the HERD to follow. It rebuilt the chain from the first block. The last screenshot showed 100% with synchronized history verified, local block 378,625 and a public head of 378,638. Those last 13 live blocks are a separate thing from the published history the node has verified.

We have also reconstructed the chain on Linux. Windows is the first public installer. There is no wallet to connect, no SICKB to buy, and no requirement to report your node to me. ChadBot is there to help, and the dashboard runs on your own computer.

One of the more interesting parts for me was watching the node work its way through the history of the 55-day batch posting problem. BuffaBull brought that problem to my attention, and we recovered the unpublished batches in November. We now have the receipts, a recorded historical checkpoint and a fresh reconstruction that gets beyond it. What was a problem has become a useful test of what we are building.

I still have more testing to do. The earlier Windows build came back after a restart but rebuilt from the beginning. We have put a saved-state improvement in this release, and I need to prove it on my laptop. I also need somebody other than me to install it and tell me where the instructions are not good enough.

There are no Lambos or motorbikes to show for this. Most people probably will not care about a screenshot of a blockchain reconstructing itself. But it means a lot to me. It is a foundation we can build upon, and we have records that will allow us to go back and check our work.

I have talked about community participation for a long time. Now there is something concrete that people can participate in. Eventually I would like to see more people running nodes, checking the network and exploring other ways to help, including from smaller devices. Validation is another step beyond running a node. I am not making promises about any of that tonight.

The technology has changed considerably since SickB started. What I stand for as its founder has not. How things are done matters to me. Even when nobody is watching.

*The original invitation to install the Windows node is withdrawn as of December 8, 2026. Please do not start a new installation.*

[Engineering record and what remains to be verified](../docs/node-runner-community-release-2026-12-07.md)
