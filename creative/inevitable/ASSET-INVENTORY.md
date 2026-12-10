# INEVITABLE — Asset inventory
Snapshot December 9, 2026. Public-safe catalogue, not a media dump. Recover before replacing. Names here are locators, not proof of cleared rights or recovered bytes.

## Status vocabulary
LOCAL: original input inspected in Creative Lab, not stored in Git. LIBRARY: a matching existing file entry located; visual/byte inspection and rights clearance still required. REFERENCE: path or record identified, original bytes not recovered. PUBLIC: public documentation read or linked from the official index. CAPTURE: real product is the source for future approved screen recording; no existing clip implied. Record per selected asset: ID, exact filename, date, artist/source, duration/dimensions, checksum of approved copy, cue window, release permission, redactions, reviewer and status. Never commit private storage URLs, credentials or raw private footage.

| ID | Source / locator | Status | Master cue |
| --- | --- | --- | --- |
| A01 | 1781.mp4 (owner's local master timing reference) | LOCAL, duration verified; copyrighted audio, no publication | 00:00–02:30.25 |
| A02 | 1786.mp4 (supplementary cue from same song) | LOCAL, waveform alignment verified; not a separate cut | 00:19.07–01:00 |
| A03 | Original cute female SickB buffalo / early PEPU-era icon | REFERENCE, exact original not identified; highest creative priority | 00:04–01:00 and outro |
| A04 | Original Artwork Memebank Telegram export, privately held by owner; existing H#3 indexing system | REFERENCE, current original files not accessible from Creative Lab | 00:04–01:00, crescendo |
| A05 | Original ChadBot wizard character; ChadBot’s Six-Meme Adventure.png | LIBRARY | 01:44–01:52.5 |
| A06 | Sick Buffalo Mic Drop Sequence.gif | LIBRARY | 01:44–01:52.5 |
| A07 | SickB Buffalo Meme Saga.png | LIBRARY | 00:26–01:23 |
| A08 | SickB Buffalo Sunset Ecosystem.png | LIBRARY | 02:22–02:30 |
| A09 | SickB Buffalo Crypto Command Center.png | LIBRARY | 01:00–01:44 |
| A10 | SickB Buffalo Penthouse Office.png | LIBRARY | 01:00–01:23 |
| A11 | Chad’s 3 A.M. Bug Fix to 9 A.M. Empire.png | LIBRARY | 01:00–01:23 |
| A12 | SickB Ecosystem: From Community to Chain.png | LIBRARY | 00:54–01:23 |
| A13 | SickB Neon Ecosystem Triptych.png | LIBRARY | 00:54–01:23 |
| A14 | Neon Buffalo Story in SickB.png | LIBRARY, later UI mockup not original character art | reference only |
| A15 | 1766.mp4, 1767.mp4, VID_20261208_004539_219.mp4 | REFERENCE, prior creative uploads; bytes not recovered | historical montage, TBD |
| A16 | Original Thailand vacation/hotel/Mekong footage and photos | REFERENCE, specific originals not recovered | 00:19–00:41, outro |
| A17 | Migration announcement #26694, channel #26688, recipient confirmation #28387, private migration roster | PUBLIC provenance; original media REFERENCE | 00:26–00:48 |
| A18 | Website Social, Vault, DEX, Bridge, Scan, Node Lab, My Node/My Herd/Herd Radio | CAPTURE, existing source and interface; no fabricated screen | 00:54–02:22 |
| A19 | Original engineering screenshots / December 3 reconstruction sequences and receipts | PUBLIC reports; original screenshot bytes and telemetry sequence REFERENCE | 01:23–02:22 |
| A20 | December 9 recovery JSON reports and restart-rebuilding screenshot observation | LIBRARY for reports; screenshot bytes REFERENCE; use public sanitized evidence for release | 01:36–02:22 |
| A21 | BuffaBull's external chain 5016 and block 10 dedication readback, December 9 at 15:57:42 UTC | PUBLIC, external developer on a separate machine using SickB's public RPC. Successful receipt, event and 907-byte dedication reproduced. Credit BuffaBull for this scoped readback. [Evidence](../../evidence/genesis-block-10-readback-2026-12-09.md) · [PR #13](https://github.com/SickBuffChad/sickb-ecosystem/pull/13) | 01:00–01:23 or 02:10–02:22 |
| A22 | [Node Runner replay fixture](replay/node-runner-observations.json) and [source inventory](EVIDENCE-AND-REPLAY.md) | PUBLIC, six sparse sequences from engineering reports. Timed log and collector observations, timed lid-resume samples and ordered-only HUD transcriptions | 01:23–01:44 and 01:52.5–02:22 |

## Memebank recovery
The internal December 1 engineering record documents the Artwork Memebank export: 318 messages (29 Apr 2025–18 Feb 2026), 171 with media, approx. 76 photos, 57 stickers, 35 GIFs/videos, 4 animated stickers. First indexing run: 158 cards, 0 failures, 47 flagged, 8 near-duplicate groups covering 24 items. The owner's description of over 200 original assets may reflect a broader or later collection; current physical count unverified. Existing index preserves date, artist/poster, caption, description, flags, tags and file provenance. Review flags and contributor permissions; a posting approval is not automatically a film license.

Internal website repository locators (access-controlled, source not copied here): docs/social/49-chadbot-memes-and-repo.md; scripts/chadbot/brain/meme-index.mjs; scripts/chadbot/brain/meme-review.mjs. Ask the authorized owner/operator to export a sanitized existing catalogue using its read-only list-all operation, then retrieve only chosen original assets through an approved private transfer. Do not rerun index unnecessarily or export entire brain/configuration. Exact private filesystem location is retained outside this public branch.

Previously inventoried website candidate artwork: public/images/brand/1.jpg through 19.jpg; public/images/brand/IMG_20250505_135541_271.png; public/spl/avatars/vault/og-chad-s4.png. Exact original female character match unverified. Compare visually with early archive before selecting or generating anything.

## Product and public engineering evidence
- [Website](https://sickb.io), [Bridge](https://sickb.io/bridge), [Scan](https://sickb.io/explorer), [Node Lab](https://sickb.io/nodes). Actual capture still needed; no authenticated secrets or user data.
- Website source locators (authorized access): src/app/nodes/AmbientSpectrum.tsx, SyncProgress.tsx, syncProgress.module.css, HerdRadio.tsx, NodeLab.tsx. Local My Node resides in the private Node Runner repository; consult existing approved HUD source without exporting private code.
- [Historical provenance](../../evidence/historical-provenance.md) and [history](../../docs/history.md).
- [Block 10 dedication](../../evidence/genesis-block-10.md).
- [November 9 recovery](../../docs/batch-posting-recovery-2026-11-09.md) and [December 2 receipts](../../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md).
- [Matched bridge transfers](../../evidence/bridge-matched-transfers-2026-11-25.md).
- [December 3 genesis reconstruction](../../docs/independent-mainnet-reconstruction-2026-12-03.md).
- [December 6 overnight recovery](../../docs/node-lab-overnight-recovery-2026-12-06.md).
- [December 9 migration evidence](../../evidence/windows-node-migration-2026-12-09.md).
- [Founder journal](../../founder-journal/README.md).

Do not upload raw receipts containing private wallet rosters or personal data; use published evidence or approved sanitized crops. No assets generated or imported into this public branch at establishment.

## 2026-12-09 | Film production recovery
The following original library files were recovered as actual bytes and inspected locally. They remain off public Git. A03 is improved but not closed: `split_buffalo_images_5_files.zip` contains one actual image, `001.png` (1804×2048 RGBA), an archived five-character sheet including a pink-clad female buffalo and a Thailand traveler. The female is a provisional protagonist pending founder confirmation of the exact original design. No new character generated. A06 mic-drop GIF was recovered and used (9 frames); A05, A08, A09 and the Neon SICKB Buffalo Badge were also recovered and visually inspected. The full server meme-bank media collection remains unavailable.

| Source recovered | Private rough cut use |
| --- | --- |
| sickb_herd_radio_human_story_v2.mp4 | 00:19–00:26 and 02:22–end; archived travel footage, date unverified |
| SickB_Where_We_Started.mp4 | 00:26–00:33 and 00:41–00:48; prior promotional footage, not a migration receipt |
| Archived female buffalo from 001.png | 00:04–00:19, 00:33–00:41, 00:48–01:00; motion compositing, not phoneme lip-sync |
| sickb_herd_radio_takeoff_montage.mp4 | 00:54–01:00; existing product imagery |
| SickB_Vault_Trade_and_Share_Mobile.mp4 | 01:00–01:14; existing Social and Vault recording |
| SickB_Everything_Orbits.mp4 | 01:14–01:23; existing ecosystem promo |
| SickB_Putting_In_The_Work_v2.mp4 | 01:23–01:36; archived reconstruction promo |
| 1772.mp4 | 01:36–01:44 and 01:52.5–02:12; recovered node display recording |
| Sick Buffalo Mic Drop Sequence.gif | 01:44–01:52.5; existing character animation |
| sickb_node_lab_take_flight_60s.mp4 | 02:12–02:22; prior Node Lab promo |
| messages42.zip | Recovered historical archive HTML; actual message #26694 and #28387 read privately, short anonymized excerpts used at 00:26–00:48 |

Also recovered and visually sampled `1766.mp4`, `1767.mp4`, `1784.mp4`, `1693.mp4`, `VID_20261208_004539_219.mp4`, `1620.mp4`, `SickB_Did_You_Forget_Trailer.mp4`, `SickB_All_Roads_DJ_Mix.mp4`, and `SickB_Lit_The_Match.mp4`. Some contain old price-oriented material or previous text-heavy edits and were not selected. `SickB_ChadBot_Memes.zip` contains two existing artwork files, not the full meme bank. The original April 2025 hotel/vacation clips, exact initial character, migration receipt media, and clean source telemetry remain recovery priorities. No raw archive, media, audio, or private file URLs are committed.

## Cut 04 source recovery
A21: owner-supplied 1799.mp4 (112 seconds, screen recording of RRRRR's existing YouTube video, k2QDI6oxb4U). Actual bytes inspected privately. Contains early SICK BUFFALO branding, opening Thai-lady meme excerpt, colorful animated buffalo/story scenes, Ethereum launch typography and original Welcome icon. Source is a screen recording, not the original high-resolution project/render. Exclude YouTube interface and obsolete token marketing claims; permission for reuse/public distribution and clean original render remain pending. Exact spoken words have not been transcribed or independently verified. No video/audio committed.

A22: existing 1772.mp4 recorded node display, source 43.3–45.3 s Unknown; 45.46–45.97 s genuine green-bar transition. Cut 04 places Unknown at 1:47–1:49 and time-stretches the real UI transition to 1:49–1:52.5, retaining recorded 100% readout and explicitly labeling slow motion. This is the display animation of a reported published-history verification result, not a new measurement of blockchain work or elapsed sync time.
