# ep-003 White Gold (guano): deliverables

**Status:** v12 is the final cut (11:01, 1920x1080), 2026-12-24: the approved v11 with the three birds at 2:49 redrawn, as the owner asked. Not uploaded to YouTube yet.
**v13, in progress (2026-12-27):** the changes asked for on the v12 review page, collected in `final_v13/make_v13.py`. So far one shot, 6b-1 (9:16.8): the law book
is bigger, its title stays inside the frame, and it opens to two different pages (`final_v13/law_book.js`). Preview only: the film itself is still v12.
**Next:** the owner's other notes on the v12 page, then the full v13.
**Changed in v12:** only the shot at 2:49 to 2:53. The three code-drawn birds (cormorant, booby, pelican) are now cut-paper birds made from real CC0 photos
(`final_v12/bird_art.py`, `final_v12/make_v12.py`). Only chapter 3 was rendered again; the other five chapters and the sound are v11's own files
(`final_v12/finish.sh`). Checked: sound and the other chapters identical to v11, every frame of the shot has its birds, no flicker, all public files
downloaded without sign-in and identical to the local ones.
**Final checks of v11 (2026-12-24):** all 19,849 frames scanned for flicker (`episodes/ep-006-gps/final_v1/check_blink.py`, plus a finer pass for
changes repeating every 2 to 8 frames): every hit is intended movement, no leftovers. Sound -15.1 LUFS, true peak -1.2 dBFS.
`tools/score_mix.py` was changed by other work at 01:23 on 2026-12-24, after this film's mix was made: mixing again may change the levels, so keep
this `mix.wav` unless the owner asks for new sound.
**Changed in v11:** the owner's requests of 2026-12-24 (`final_v11/owner_notes_v10.json`). The channel's full name, Story of Everything
Interesting, is in the corner of every shot. No squares in the opening: each appears when its chapter is named. Every chapter opens with a
card, and the voice says its number and name. The whole film now uses the channel's own music (`score/`, draft 0.1, not yet formally
approved; plan: `final_v11/music_plan.json`). The approved v10 voice and pictures are otherwise unchanged.
Script: `script.md` (same as `final_v11/build_v11/script.md`); sources: `final_v11/`.
**Upload kit:** one page with everything for YouTube: https://claude.ai/artifact/MqsBEEMLEgWkNqgt2gHo84 (text: `publish.md`; thumbnails, subtitles and the page: `publish/`).
All files for the upload in one public folder: https://drive.google.com/drive/folders/19MhZVj51QVke0F9S9VJStJOTUGo292lC.
**Thumbnail A (2026-12-24):** the owner likes it, but not its bird, and not one big new bird either: they asked for 20 to 30 small ones at random places
on the mountain. It now has 30 guanay cormorants in cut paper (`publish/thumb_art.py` sheet-poses, from a CC0 photo; cut out with `publish/split_sheet.py`
and `key_bird.py`; placed by `publish/thumbnail.html`) on the original hill, with the original words, ship and sea. All links kept. Thumbnail C got a new booby on 2026-12-24
(`publish/thumb_art/booby-cut.png`; the old picture is `publish/thumbnail-c-v1.jpg`).
**Changed in v10:** the owner's one note on the v9 page (`final_v10/owner_notes_v9.json`): the lines about nitrogen in the air left chapter 3
and now come in chapter 5, when Crookes names the air as the way out. The whole narration is one new take, never stretched (one paragraph,
number 14, comes from another full take). Script: `final_v10/build_v10/script.md`; sources: `final_v10/`.
**Changed in v9:** the owner's six notes on the v8 page and three chat requests (`final_v9/owner_notes_v8.json` has every note and reply).
New opening (zoom to Birmingham, the bread riot, the price of a loaf); people and food in two stacked columns; "Clearly, he was wrong";
split-screen census; "full of nitrogen"; the contract labourers removed; the head tax in plain words; the loans and the railway cut to
a few lines. Script: `final_v9/build_v9/script.md`; sources: `final_v9/`.
**Review page (2026-12-27), use this one:** v12, https://claude.ai/artifact/Vc9evmpcsxz8JuvQptaZGW, 48 clips, notes in db collection `notes-v12`; built by `review/build_v12_page.py`
from v11's clips, only 3a-2 (the three birds) cut again. It has a new link because the v11 page (`1cTz714AvTp2WtawhyNGs3`; nobody left a note on it) belongs to another Claude
account, which the one in use on 2026-12-27 cannot open. That account also has the v7 page, `TNWucdhdbVfrbEyh8wR9sY`, with the owner's 34 notes, all done in v8.
**Next:** upload to YouTube with the kit. The music library itself (`score/`) still needs the owner's own approval.

| Deliverable | Version | Date | Local path | Size | Drive | Account | Artifact |
|---|---|---|---|---|---|---|---|
| Full cut, final | v12 | 2026-12-24 | `episodes/ep-003-guano/out/ep-003-guano-v12.mp4` | 361.9 MB | [open](https://drive.google.com/file/d/14zxCFJZpLuHxuTun5XISezKeTt89zL07/view) | channel Drive | https://claude.ai/artifact/MqsBEEMLEgWkNqgt2gHo84 |
| Full cut | v11 | 2026-12-24 | `episodes/ep-003-guano/out/ep-003-guano-v11.mp4` | 361.8 MB | [open](https://drive.google.com/file/d/1ZzxrB0vQd5pKiFL2S-aW2Dh0K77duNSL/view) | channel Drive | https://claude.ai/artifact/MqsBEEMLEgWkNqgt2gHo84 |
| Full cut, final, public copy (no sign-in needed) | v12 | 2026-12-24 | `episodes/ep-003-guano/out/ep-003-guano-v12.mp4` | 361.9 MB | [open](https://drive.google.com/file/d/13PfIaIjI2T6-d0LeZELiPoUkcQnuMzeb/view) | personal Drive (public folder) | https://claude.ai/artifact/MqsBEEMLEgWkNqgt2gHo84 |
| Full mix, final (same sound in v11 and v12) | v11 | 2026-12-24 | `episodes/ep-003-guano/build_v11/audio/score/mix.wav` | 190.6 MB | [open](https://drive.google.com/file/d/1VJGWxr-WPUTjlqQ147m82s5vvwzRbRBM/view) | channel Drive | - |
| Narration | v11 (v12 uses the same voice) | 2026-12-24 | `episodes/ep-003-guano/build_v11/audio/narration.wav` | 63.5 MB | [open](https://drive.google.com/file/d/1WtljgTO5M64P0XgUrYNHqzii93NcPED8/view) | channel Drive | - |
| Review page, clips and posters | v12 | 2026-12-27 | `episodes/ep-003-guano/review/index.html`, `review/v12/` | 37.6 MB | [folder](https://drive.google.com/drive/folders/1aC5willa342CPQPCaJHZDrJlDWR3EAzW): the page, 48 clips, 48 posters, clip list and shortcut, all checked | channel Drive | https://claude.ai/artifact/Vc9evmpcsxz8JuvQptaZGW |
| Review preview: shot 6b-1 as it will be in v13 | v13 | 2026-12-27 | `episodes/ep-003-guano/review/v13/6b-1.mp4` | 390 KB | [open](https://drive.google.com/file/d/1yZ8fSGbzOzqoNMRIkQ50WIpfKyBPZ3GZ/view) | channel Drive | https://claude.ai/artifact/Vc9evmpcsxz8JuvQptaZGW (under the note on clip 43) |
| Review page, clips and posters | v11 | 2026-12-24 | `episodes/ep-003-guano/review/v11/` (the page itself is in the Drive folder) | 37.6 MB | [folder](https://drive.google.com/drive/folders/1Hp6raGau2TKxh77fgpeaEXOz1Sgp6GSB) | channel Drive | https://claude.ai/artifact/1cTz714AvTp2WtawhyNGs3 (another Claude account) |
| Upload kit page | v12 | 2026-12-24 | `episodes/ep-003-guano/publish/index.html` | 1.4 MB | [folder](https://drive.google.com/drive/folders/10LMDbGmb7UAJub_iKxWww-dNSyV89YaE) | channel Drive | https://claude.ai/artifact/MqsBEEMLEgWkNqgt2gHo84 |
| Upload kit text | v12 | 2026-12-24 | `episodes/ep-003-guano/publish.md` | 4 KB | [open](https://drive.google.com/file/d/1Q7ABHq-1ctnHhvo80roRZjRpE3LVEhm4/view), [public copy](https://drive.google.com/file/d/1xlqHrBWvWUihs4XinAxyj-4g1DvDyQA3/view) | channel Drive | - |
| Script, final (unchanged in v12) | v11 | 2026-12-24 | `episodes/ep-003-guano/script.md` | 9 KB | [open](https://drive.google.com/file/d/1DbIdEHJjDhQiwpyHvTmUfVVRvldzg7Qe/view), [public copy](https://drive.google.com/file/d/1zVIPtWapcs7kXTeXI7-Q5IPvTTHovEzB/view) | channel Drive | https://claude.ai/artifact/MqsBEEMLEgWkNqgt2gHo84 |
| Subtitles, English (unchanged in v12) | v11 | 2026-12-24 | `episodes/ep-003-guano/publish/captions-en.srt` | 14 KB | [open](https://drive.google.com/file/d/1b-WKJN1mcuPlPaqCfEsDZzhpMGuIaBoy/view), [public copy](https://drive.google.com/file/d/1nKDG1-Scpr2dDt8a7odCz4_2VWe7wT--/view) | channel Drive | - |
| Thumbnail A, 30 small birds (recommended) | v11 | 2026-12-24 | `episodes/ep-003-guano/publish/thumbnail-a.jpg` | 518 KB | [open](https://drive.google.com/file/d/1ywRuPq48dpZL9efY4hAGoTeUtNttwylw/view), [public copy](https://drive.google.com/file/d/1ALaSzojF5ch14dElxPMTzfey42UeAlD3/view) | channel Drive | - |
| Bird art for the film and the thumbnails (all birds, scenes that were turned down, reference photos), and older thumbnails | v12 | 2026-12-24 | `episodes/ep-003-guano/publish/thumb_art/`, `final_v12/art/`, `publish/thumbnail-a-v1.jpg`, `-a-v2.jpg`, `-c-v1.jpg` | 22.2 MB | [folder](https://drive.google.com/drive/folders/1U6dLlta_qULu3kyd7sD1XraQCHO8kt3d) | channel Drive | - |
| Thumbnail B | v11 | 2026-12-24 | `episodes/ep-003-guano/publish/thumbnail-b.jpg` | 483 KB | [open](https://drive.google.com/file/d/1UVsRFqKosfG7nZmj-Lu43BJz_A750IoO/view), [public copy](https://drive.google.com/file/d/1_3OHIHF55aDRKArYJbKtPypnLK0tPdl8/view) | channel Drive | - |
| Thumbnail C, new booby | v12 | 2026-12-24 | `episodes/ep-003-guano/publish/thumbnail-c.jpg` | 436 KB | [open](https://drive.google.com/file/d/1GA-BODTxYigjEkcO7SA29dFVlUzrQTPt/view), [public copy](https://drive.google.com/file/d/1q8F-cmmg4yEF1EfEkBH4r9t2sz95WOge/view) | channel Drive | - |
| Full cut | v10 | 2026-12-23 | `episodes/ep-003-guano/out/ep-003-guano-v10.mp4` | 355.8 MB | [open](https://drive.google.com/file/d/1Xz-_UTXx2mX-MbM_6Bt-app5aRe8ossQ/view) | channel Drive | - |
| Full mix | v10 | 2026-12-23 | `episodes/ep-003-guano/build_v10/audio/mix.wav` | 186.7 MB | [open](https://drive.google.com/file/d/1WmSIICn6kfJ2eqknxJmRQU74DCp144UY/view) | channel Drive | - |
| Review page, clips and posters | v10 | 2026-12-23 | `episodes/ep-003-guano/review/v10/` (the page itself is in the Drive folder) | 37.2 MB | [folder](https://drive.google.com/drive/folders/1H524OvRW0QMMEkFcba7rJelvL6UzjHtD) | channel Drive | same link, now shows v11 |
| Full cut | v9 | 2026-12-23 | `episodes/ep-003-guano/out/ep-003-guano-v9.mp4` | 348.6 MB | [open](https://drive.google.com/file/d/1pT2nkGLcH1Taaz1rUfYDYe3ePRYUvR9F/view) | channel Drive | - |
| Full mix | v9 | 2026-12-23 | `episodes/ep-003-guano/build_v9/audio/mix.wav` | 183.9 MB | [open](https://drive.google.com/file/d/1GYVdYSi8YFVD47GHIssXJWv37kA5icYn/view) | channel Drive | - |
| Review page, clips and posters | v9 | 2026-12-23 | `episodes/ep-003-guano/review/v9/` (the page itself is in the Drive folder) | 36.9 MB | [folder](https://drive.google.com/drive/folders/1e5d2_FOZ9PAW2DeoAgVDahBPqdIG8wR0) | channel Drive | same link, now shows v11 |
| Full cut | v8 | 2026-12-22 | `episodes/ep-003-guano/out/ep-003-guano-v8.mp4` | 381.3 MB | [open](https://drive.google.com/file/d/1SeLxn_UYrxZlsjUfklD0d8BzClXbU5CX/view) | channel Drive | - |
| Full mix | v8 | 2026-12-22 | `episodes/ep-003-guano/audio/mix_v8.wav` | 225.2 MB | [open](https://drive.google.com/file/d/1CRSxQjCD_9XuCFXWqJ_0mtSa1m0nqjSX/view) | channel Drive | - |
| Review page, clips and posters | v8 | 2026-12-23 | `episodes/ep-003-guano/review/v8/` (the page itself is in the Drive folder) | 41.2 MB | [folder](https://drive.google.com/drive/folders/1yyzXF5663R2m2iXuJLEHXl1lh_aNlTUD) | channel Drive | same link, now shows v11 |
| Review page, with notes | v7 | 2026-12-22 | `episodes/ep-003-guano/review/index.html` | - | [folder](https://drive.google.com/drive/folders/1msBTjyrheWUpT0s6v8cZ5B0q-oThy-8B) | channel Drive | https://claude.ai/artifact/TNWucdhdbVfrbEyh8wR9sY |
| Review page, first copy | v7 | 2026-11-23 | - | folder | [open](https://drive.google.com/drive/folders/1g7ad2RCaz3hgX98kmZuvgQ4CjWLjLOOV) | channel Drive | - |
| Review page, clips and posters | v6 | 2026-11-22 | `episodes/ep-003-guano/review_v6_built/` | 36.1 MB | [folder](https://drive.google.com/drive/folders/1pxARrlSd3bdocPRRBIW7mf0hVogmkyiB) | channel Drive | same link, now shows v11 |
| Full cut | v7 | 2026-11-23 | `episodes/ep-003-guano/out/ep-003-guano-v7.mp4` | 392.1 MB | [open](https://drive.google.com/file/d/1MCNyg5st68OuEBGUTu6HonYR3ttoYsKT/view) | channel Drive | https://claude.ai/artifact/TNWucdhdbVfrbEyh8wR9sY |

## Shot previews, v8
All in [one folder](https://drive.google.com/drive/folders/14B3E2GTmYHKV0mx2zC-oWgM70Pgg5vel); these carry the v7 sound.

| Shot | Date | Local path | Size | Drive |
|---|---|---|---|---|
| 1a-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-1a-1.mp4` | 1.5 MB | [open](https://drive.google.com/file/d/1oMw8645mxjvhPi4_TdmholYUA8Kw_W-J/view) |
| 1a-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-1a-2.mp4` | 0.8 MB | [open](https://drive.google.com/file/d/1MSRNR_Tt-QkIclpzi7k6ytxvOXIjQRSa/view) |
| 1a-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-1a-3.mp4` | 3.0 MB | [open](https://drive.google.com/file/d/1HWiJp1fHMKO_IWl-I97zWBWlBmmb5bCN/view) |
| 1b-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-1b-1.mp4` | 1.4 MB | [open](https://drive.google.com/file/d/1KKKECmhklwUVqzDfpkQidBJQ3YGVfFFL/view) |
| 2a-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-2a-1.mp4` | 0.6 MB | [open](https://drive.google.com/file/d/1DpbY2flWUeYg9r-0p5_F9um7d3PyUB8W/view) |
| 2b-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-2b-2.mp4` | 0.9 MB | [open](https://drive.google.com/file/d/1-hqJGEz4QIAOoxEmrZkpSyqPBKjrEXXn/view) |
| 2b-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-2b-3.mp4` | 2.8 MB | [open](https://drive.google.com/file/d/1LDAw3uiOYjnZit_DYgCiOPT-kuvdgWZJ/view) |
| 3a-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3a-1.mp4` | 1.4 MB | [open](https://drive.google.com/file/d/1KdaPyX20vv4CIjz8e2wu__ejcyl4db6m/view) |
| 3a-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3a-3.mp4` | 2.2 MB | [open](https://drive.google.com/file/d/1PS_kRj_TIoy0YP8-PwfRsZxo7MyKSWnK/view) |
| 3b-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3b-1.mp4` | 1.7 MB | [open](https://drive.google.com/file/d/1bSkUKORadCG86Wj_zJhdAYUN9g4AT48c/view) |
| 3b-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3b-3.mp4` | 1.9 MB | [open](https://drive.google.com/file/d/1PpxkCO9G1EaSh0LbHxTf1YpYH81R0Rql/view) |
| 3b-4 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3b-4.mp4` | 1.5 MB | [open](https://drive.google.com/file/d/1uNKyi2u7B3__cMmItTlBL5oKDHqrAqLW/view) |
| 3c-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3c-1.mp4` | 1.7 MB | [open](https://drive.google.com/file/d/1FqvvDnMGoSITOAdcrp3vHc7xmQusMd-h/view) |
| 3c-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3c-2.mp4` | 1.2 MB | [open](https://drive.google.com/file/d/1iuYpKBoiOppfcsnBa1A08H6Sd3elE1wn/view) |
| 3c-4 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-3c-4.mp4` | 0.5 MB | [open](https://drive.google.com/file/d/1ghVXK-Yjq3MNpNKJRPRY0qkniFN1q3sK/view) |
| 4a-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4a-1.mp4` | 0.9 MB | [open](https://drive.google.com/file/d/1C4Q6zYEehYLjyo2o3WWGY5-LRMpcAJuX/view) |
| 4a-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4a-2.mp4` | 1.6 MB | [open](https://drive.google.com/file/d/1GMCUBqmbOV1attbQNfMQW09fZeAr98Dz/view) |
| 4a-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4a-3.mp4` | 1.6 MB | [open](https://drive.google.com/file/d/1hjeSFASCeC-QR5rgedaUNbhthaQBMlam/view) |
| 4b-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4b-1.mp4` | 1.0 MB | [open](https://drive.google.com/file/d/16U5yVYC-auKMtlYNdgUUh4nrodDSIrsf/view) |
| 4c-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4c-1.mp4` | 1.6 MB | [open](https://drive.google.com/file/d/1cJOEPTznVYc0X9qcExq5IzWMp4mIkGO9/view) |
| 4c-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4c-2.mp4` | 1.6 MB | [open](https://drive.google.com/file/d/1rEUmFrJnQ5KtyqOZkNVSXFuMAMlg4QFG/view) |
| 4c-4 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4c-4.mp4` | 1.5 MB | [open](https://drive.google.com/file/d/1rkY_3t5-QM3XlJaqkvCsQy94MpZuyf5h/view) |
| 4c-5 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-4c-5.mp4` | 1.6 MB | [open](https://drive.google.com/file/d/10ayGhO6CrJhclhicMdPUdCMkEZvi6QIP/view) |
| 5a-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-5a-1.mp4` | 1.6 MB | [open](https://drive.google.com/file/d/1kq3rSv1C9FQrHKZ80i0vuYoJ6QSGNr2z/view) |
| 5a-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-5a-2.mp4` | 2.3 MB | [open](https://drive.google.com/file/d/1w1gTIZrdNg64a5vhO88TUeXmzQatskbr/view) |
| 5b-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-5b-1.mp4` | 2.5 MB | [open](https://drive.google.com/file/d/13gNg1ybcryvQeOcEq4NgatolwN6Den2E/view) |
| 5b-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-5b-3.mp4` | 1.3 MB | [open](https://drive.google.com/file/d/17MV-rttVZcxTEVXVGABkXlrRHDuMx-OD/view) |
| 5b-4 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-5b-4.mp4` | 0.9 MB | [open](https://drive.google.com/file/d/1ymmiTqkaEKhB_hFWPLhwam_dypUccbq3/view) |
| 6b-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-6b-1.mp4` | 0.6 MB | [open](https://drive.google.com/file/d/1juHDIJOJczcdMIHjqQFitV206riENkCf/view) |
| 6b-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-6b-2.mp4` | 1.5 MB | [open](https://drive.google.com/file/d/1Gdq0G4fJqC6XQrSsP0rsmRu4JIN5OkG-/view) |
| 6b-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-6b-3.mp4` | 2.2 MB | [open](https://drive.google.com/file/d/12oOrYixj_Dypek3x8UBNKreT9Kv3rrGk/view) |
| 6c-1 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-6c-1.mp4` | 1.8 MB | [open](https://drive.google.com/file/d/1wUjYiQnsyWtwF_9B4Aid1xQ1C72zIKHJ/view) |
| 6c-2 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-6c-2.mp4` | 1.8 MB | [open](https://drive.google.com/file/d/1e-QguOHHAAxjXdKnfgklQ5xMl5m3We0G/view) |
| 6c-3 | 2026-12-22 | `episodes/ep-003-guano/review/v8-preview/ep-003-v8-preview-6c-3.mp4` | 2.9 MB | [open](https://drive.google.com/file/d/1XAYY5c_XfnHmiTcdCf0NCDpnW8FLh9JX/view) |
| Portraits (4, public domain; Humboldt, Fillmore, Webster, Harrison) | all | 2026-12-25 | `episodes/ep-003-guano/assets/portraits/` | 1.6 MB | [open](https://drive.google.com/drive/folders/1xntgwKw5b4DkU_wc7l_6vMcME2LUHib6) | channel Drive | - |

Older cuts are only in the personal Drive, old channel-name folder.
