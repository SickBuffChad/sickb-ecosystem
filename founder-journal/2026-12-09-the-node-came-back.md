# The Node Came Back

**December 9, 2026 | SickB Founder Journal | Joshua Spoehr**

When I need to update the Arbitrum One node that SickB depends on, one of the places I learn about the update is a Telegram message board. The announcement tells me which Nitro image to use, links to the release notes and explains any configuration changes. Then it is my responsibility to make it happen.

That is part of running infrastructure. But I don't expect everyone who wants to participate in SickB to become a systems administrator.

Yesterday I spent more than fourteen hours working on our Windows community node updater. Today the node came back green.

## What actually happened

Our original experimental Windows release, 0.1.0, had already been withdrawn following a security review. We needed to update an existing installation without throwing away its blockchain database.

The first attempt stopped Nitro cleanly, saved its state and passed the dedicated Linux environment's isolation checks. Then Ubuntu's snapshot servers started returning HTTP 500, 502 and 503 errors. The update stopped rather than allowing the node to start without completing security maintenance.

That was a real problem. A customer should not have to troubleshoot Ubuntu repositories just to update a SickB node.

The new 0.1.3 candidate was built to recover from that situation. It can retry downloads within defined limits and retrieve the exact package files from alternative Ubuntu servers, checking them against hashes obtained from the signed snapshot at release time. It also fixes a separate problem in continuing an interrupted update.

This morning the snapshot server still did not deliver all the required indexes. The fallback obtained 115 packages from Ubuntu's main archive, verified their sizes and SHA-256 hashes, and completed maintenance. The updater replaced the SickB program files, preserved the existing database and configuration, and finished with exit code zero.

After resuming the node, I could see it recover from saved state at block 380,497. It did not go back to genesis.

The next screenshot showed:

| Local observation | Result |
| --- | --- |
| Local block | 381,279 |
| Sampled public latest head | 381,359 |
| Progress toward latest sampled head | 99.98% |
| Measured local advancement | 782 blocks in 16 seconds |
| Published safe-head coverage | Covered |
| Safe block hash | MATCH |
| Historical checkpoint 306,978 | MATCH |

My existing V3 node also returned to green. It had shown a temporary catch-up delay during maintenance; we have not established its cause.

## Why I care about the update button

A typical upstream release notice, such as the [Nitro v3.13.0 release notes](https://github.com/OffchainLabs/nitro/releases/tag/v3.13.0), describes new software and operator responsibilities. The announcement I received also pointed to the [Arbitrum transaction-submission changes notice](https://docs.arbitrum.io/notices/transaction-submission-changes-notice) and explained a new RPC configuration setting.

That is useful information for an infrastructure operator. I want someone running SickB at home to have another option: download the reviewed package, select Update SickB Node, and return to a dashboard that shows whether the node is actually working.

We are not replacing Nitro. SickB is built on Ethereum, Arbitrum and Offchain Labs' work. We are building the operating experience around it. Today's test updated the SickB Node Runner application and its dedicated environment, not the Nitro engine version or the parent-chain node.

The goal is not to hide what the infrastructure is doing. It is to make the important parts visible without requiring everyone to learn the same commands I have had to learn.

## What remains

This was one founder-operated Windows test, not a general release or a security audit. We still need fresh-install testing, restart recovery, native Linux migration and independent community acceptance. We also need better maintenance progress messages, and ideally downloads completed before stopping a working node. The temporary pause and the manually disabled startup task required a lab-specific resume procedure.

There is no new invitation to install the withdrawn version. The public rollout remains on hold.

But we have a result we did not have yesterday: an interrupted update recovered, the existing blockchain data was loaded, the node advanced, and its sampled history matched.

That is worth recording. The next person should not have to spend fourteen hours doing what we have already learned how to do.

[Engineering evidence](../evidence/windows-node-migration-2026-12-09.md) | [SickB.io](https://sickb.io)
