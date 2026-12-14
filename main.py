import os

TEXT = """1 REF SHEET once: front/side/3-4/back, 6 expressions/4 poses. Identity block, verbatim always: "Milo,7,round face,amber eyes,black bob+red clip,teal hoodie,3-heads-tall,flat cel,#0E7C86/#E9B44C". Never paraphrase.
2 SHOT: [identity]+[action+expression]+[size/angle/move]+[place/time]+[light]+[style]. Neg: "new face/hair/outfit,extra fingers/limbs,morphing,text,style shift".
3 LOCK: same model/aspect/seed; ref sheet+last good frame, max ref weight; LoRA/adapter trigger first if any. 1 change/shot; wardrobe/prop/bg list/scene; start at prev end frame, match eyeline. Wrong hair/outfit=regenerate.
4 VOICE: 1 preset (age/pitch/pace/accent), all lines one session, -16LUFS, same EQ/reverb. ≤12 words/shot, 0.3s gaps; audio first, lip-sync to it. Ambience/place; music-18dB under speech; SFX on action only.
5 FINISH: 720p→2x upscale→24/30fps, deflicker/denoise; check eyes/hands at cuts. H.264 CRF18, 1920x1080/1080x1920, AAC192k. Fix: drift↑ref↓motion; flicker lock seed↓CFG; lips shorten/re-sync."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
