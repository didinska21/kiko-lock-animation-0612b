import os

ENTRY = """KIKO LOCK — change the scene, never Kiko.
1 SHEET: front/side/back, 6 expressions, 4 poses, mouths. Anchors verbatim: round cream muzzle, amber eyes, rust forehead tuft, notched left ear, teal hoodie+mustard scarf, rust#B5542D/cream#FFF3E0/teal#0F766E palette, head=1/3 body, stubby paws.
2 SHOT: [anchors]+{{ACTION/EXPRESSION}}+{{CAMERA:lens/move/framing}}+{{LIGHT}}+{{STYLE:3D clay, matte fur}}+Negative: extra fingers, outfit/color drift, morphing, text.
3 CONTINUITY: fixed seed; sheet+last frame as refs (IP-Adapter/LoRA 0.7); wardrobe/props/BG; chain last-frame→first-frame, match eyeline/direction, 6-frame overlap.
4 SOUND: one voice (young, bright, slight lisp); dialogue first, time shots to lines, lip-sync visemes, ambience bed, same 3-note motif+SFX kit, -14 LUFS.
5 QC: 2x upscale, interpolate 24fps, deflicker, fix hands/eyes, export 1080x1920+16:9 sRGB, captions burned+sidecar.
FIX: drift→raise ref weight, lower motion; flicker→same seed+deflicker; lips→re-time picture to audio."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
