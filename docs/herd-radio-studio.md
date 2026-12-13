# Herd Radio and Herd Studio

**December 2026 · Public user guide**

[Listen in Herd Radio](https://sickb.io/nodes#herd-radio) · [Open Herd Studio](https://sickb.io/nodes/studio) · [Engineering reference](herd-music-architecture.md)

Herd Radio began as an experiment alongside Node Lab. Could blockchain history become something we could listen to instead of only watching block numbers move?

Herd Studio takes that idea further. Discover a piece of SickB history, experiment with its musical interpretation and share a rendition of your own.

**Man. Machine. Blockchain.**

The blockchain supplies the historical source material. Software interprets it as music. The person listening provides creative direction. Change the music without changing the history it came from.

## Start listening

1. Open Herd Radio in a modern browser and press Play.
2. Choose a block or press **Surprise me** to discover another part of SickB history.
3. Experiment with genres, instruments and sound settings. Auto lets the software make musical choices.
4. When you hear something interesting, select **Make a tune**.

The Studio receives the Radio composition, its settings and the block being heard. It preserves the original composition range and opens at the listening position. If you have another project open, you can choose whether to replace it. Radio playback continues until you explicitly start Studio playback.

## Make a composition

Herd Studio works with a fixed range of 4 to 16 consecutive SickB mainnet blocks. Choose the starting block and length, then use the timeline to rehearse individual blocks or play the whole piece.

| Control | What it means |
| --- | --- |
| Classic | The original Herd Radio composition style. |
| Chain Score 1 | A developed musical interpretation across a range, with additional musical voices where appropriate. |
| Mute | Set a channel's level to zero. A residual drum reverb can remain audible in the original engine. |
| Solo | Audition selected instruments. Solo is not stored as part of the saved mix. |
| Track levels | Change the balance of the instruments in the composition. |
| Sound and advanced settings | Adjust available musical choices and effects. Some settings depend on the selected composer. |
| Listening volume | Adjust listening loudness separately from the saved mix. |
| Genesis Sessions | A public example using mainnet blocks 1 through 10. It is not specific to your wallet and does not confer ownership. |

Changing these controls does not modify a blockchain block.

### Your first experiment

Open Genesis Sessions in the Studio project controls. Listen using Classic, then choose Chain Score 1 and listen to the same range. Change one instrument level or musical setting and compare. Give your rendition a name, save it and try reopening it.

You can repeat this exercise with any available range. You do not need a special account or an installation of SickB's node software.

## Save, record and share

| Action | Result |
| --- | --- |
| Save project | Download an editable recipe file containing the settings and source range. |
| Open project | Reopen a compatible recipe in Studio. Radio accepts Classic projects, not Chain Score 1 project files. |
| Export WAV | Render the composition and saved mix to a local audio file. Keep the browser open until it finishes. |
| Record from start | Capture a complete take from the beginning. Most editing controls are locked during the take. |
| Record live | Capture the generated audio while you perform and change controls. Stop, then download your take. |
| Copy link | Give another person a link to your composition. They can open and listen without signing in. |
| Share to Social | Sign in if necessary, review the prepared Social draft and explicitly choose to post it. |

A live performance and a saved recipe are different things. A recording can include performance changes that the recipe does not preserve. Social sharing posts a composition link and text, not the recorded audio. Download recordings before closing the page.

## Wallets, gas and permissions

Listening, creating, saving, recording, exporting and opening a composition link do not require a wallet, gas, token approvals, a swap, a bridge operation or a Vault transaction.

Music is generated in the browser. The application reads public SickB blockchain data through the existing read service. The recording feature captures generated application audio, not your microphone. Audio exports and project downloads are local files; this workflow does not upload them.

Posting to SickB Social is optional and uses the existing account and wallet-linked sign-in workflow. Ordinary web requests and the Social service have their own data handling and logging boundaries.

See the [engineering reference](herd-music-architecture.md) for the scope of those interactions.

## An experimental creative application

A current desktop Chromium browser is a useful starting point. Recording format support, memory and audio behavior vary by browser. Long exports can take time. Physical-device and cross-browser testing remain incomplete.

The released composers documented here are Classic and Chain Score 1. Additional musical styles, expressive synthetic instruments and advanced arrangement editing are ongoing research and development; they are not promised release features.

This is a different way to explore blockchain history and participate creatively around the network. Listening, making music and sharing a rendition do not validate transactions, secure the chain, earn protocol rewards or establish onchain ownership of a composition.

**History becomes music. Music becomes history.**
