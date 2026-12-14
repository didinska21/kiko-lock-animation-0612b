# KIKO LOCK — Character-Lock Animation Formula

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/didinska21/kiko-lock-animation-0612b/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/didinska21/kiko-lock-animation-0612b/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun competition [u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

Change the scene, never Kiko: a character sheet, verbatim anchors, continuity chaining, one voice, and a QC pass keep the same character in every shot.

## How it works

Five steps in 997 characters: (1) a sheet — front/side/back, 6 expressions, 4 poses, mouths — with verbatim anchors (round cream muzzle, amber eyes, rust forehead tuft, notched left ear, teal hoodie + mustard scarf, rust/cream/teal hex palette, head = 1/3 body, stubby paws); (2) a shot template of anchors + action/expression + camera + light + 3D-clay style, with drift negatives; (3) continuity via fixed seed, sheet + last-frame references (IP-Adapter/LoRA 0.7), and last-frame→first-frame chaining with a 6-frame overlap; (4) one voice, dialogue first, lip-sync visemes, a 3-note motif, -14 LUFS; (5) QC — 2x upscale, 24fps interpolation, deflicker, hand/eye fixes, 1080x1920 + 16:9 sRGB exports, burned + sidecar captions. A FIX line maps drift, flicker, and lip problems to their remedies.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt`. Python standard library only.
