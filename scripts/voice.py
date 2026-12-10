"""Narration for a plan: one clip per scene, read by an open-source voice model (free, no API key).

Usage: python3 scripts/voice.py plans/<id>.json

Writes public/vo/<id>/<n>.wav and out/<id>/vo.json ([{i, src, dur}]); scripts/prepare.ts then stretches
each scene to fit its line and places the clips. Each scene says its `voice` text, or its caption words.

Engines (the ones VoiceStudio / OmniVoice Studio bundles, run directly so they work headless on GitHub):
  kokoro     (default) Kokoro-82M, Apache-2.0 weights, so it is fine for a paid product. Voice
             "af_heart", the channel voice (set VOICE_NAME to change, e.g. am_michael, bm_george). Fast on a CPU.
  chatterbox Resemble AI Chatterbox (MIT), expressive; VOICE_EXAGGERATION / VOICE_CFG tune the delivery.
  omnivoice  k2-fsa OmniVoice with voice design from VOICE_INSTRUCT. Its official weights are CC-BY-NC
             (non-commercial), so only use it if that licence fits.
  elevenlabs paid API, used only when VOICE_ENGINE=elevenlabs and ELEVENLABS_API_KEY are set.
Set VOICE_ENGINE=none (or leave the engine uninstalled) for a silent preview render.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ENGINE = os.environ.get("VOICE_ENGINE", "kokoro").lower()
VOICE_NAME = os.environ.get("VOICE_NAME", "af_heart")
VOICE_SPEED = float(os.environ.get("VOICE_SPEED", "1.1"))  # calm newsreader pace (Dec 10: the user found 1.38 too fast; informative over quick)
VOICE_INSTRUCT = os.environ.get("VOICE_INSTRUCT", "male, british accent, middle-aged, calm, news presenter")


def spoken(scene):
    """The line to read: the scene's `voice`, else its caption, cleaned up for speech."""
    text = scene.get("voice") or " ".join(w["t"] for w in scene["caption"])
    text = text.replace("−", "minus ").replace("→", "").replace("·", ",").replace("&", "and")
    # ALL-CAPS emphasis words read better in normal case ("NVIDIA" -> "Nvidia"); short tickers stay.
    text = re.sub(r"\b([A-Z]{5,})\b", lambda m: m.group(1).capitalize(), text)
    return re.sub(r"\s+", " ", text).strip()


def write_wav(path, audio, sr):
    import numpy as np
    import soundfile as sf

    audio = np.asarray(audio, dtype="float32").reshape(-1)
    peak = float(np.max(np.abs(audio))) or 1.0
    # Trim the model's leading/trailing silence (keep 40 ms): dead air is what makes a reel feel slow.
    loud = np.flatnonzero(np.abs(audio) > peak * 0.02)
    if loud.size:
        pad = int(sr * 0.04)
        audio = audio[max(0, loud[0] - pad):loud[-1] + pad]
    sf.write(str(path), audio / peak * 0.9, sr)


def kokoro_engine():
    import numpy as np
    from kokoro import KPipeline

    pipe = KPipeline(lang_code="b" if VOICE_NAME.startswith("b") else "a")

    def say(text, path):
        chunks = [np.asarray(audio) for _, _, audio in pipe(text, voice=VOICE_NAME, speed=VOICE_SPEED)]
        write_wav(path, np.concatenate(chunks), 24000)
    return say


def omnivoice_engine():
    import torch
    from omnivoice import OmniVoice

    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", dtype=torch.float32)

    def say(text, path):
        audio = model.generate(text=text, instruct=VOICE_INSTRUCT)
        write_wav(path, audio[0] if isinstance(audio, (list, tuple)) else audio, 24000)
    return say


def chatterbox_engine():
    # Resemble AI Chatterbox (MIT): more expressive than Kokoro. VOICE_EXAGGERATION 0.5 is calm, 0.7+ punchy;
    # a lower VOICE_CFG slows and steadies the delivery. Its output carries Resemble's inaudible watermark.
    from chatterbox.tts import ChatterboxTTS

    model = ChatterboxTTS.from_pretrained(device="cpu")
    ex = float(os.environ.get("VOICE_EXAGGERATION", "0.5"))
    cfg = float(os.environ.get("VOICE_CFG", "0.5"))

    def say(text, path):
        write_wav(path, model.generate(text, exaggeration=ex, cfg_weight=cfg).squeeze(0).numpy(), model.sr)
    return say


def elevenlabs_engine():
    key = os.environ["ELEVENLABS_API_KEY"]
    voice = os.environ.get("ELEVEN_VOICE_ID", "onwK4e9ZLuTAKqWW03F9")

    def say(text, path):
        body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2",
                           "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}).encode()
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128",
                                     data=body, method="POST",
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        mp3 = path.with_suffix(".mp3")
        with urllib.request.urlopen(req, timeout=120) as r:
            mp3.write_bytes(r.read())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), str(path)], check=True)
        mp3.unlink()
    return say


def load_engine():
    if ENGINE in ("", "none", "off"):
        return None
    try:
        return {"kokoro": kokoro_engine, "chatterbox": chatterbox_engine, "omnivoice": omnivoice_engine,
                "elevenlabs": elevenlabs_engine}[ENGINE]()
    except (ImportError, KeyError) as err:
        print(f"Voice engine '{ENGINE}' is not available here ({err}); silent preview.")
        return None


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True)
    return round(float(out.stdout.strip()), 3)


# Scene caps (each scene lasts its line + a 0.6 s pause to read the screen): the opening line 3.8 s, the optional
# second hook shot (scene 2, "hook": true) 4 s, every other story beat 6.6 s (Dec 10: the user found the reels too
# fast; room for a full explanation, one idea per scene). Clip caps below are those minus the pause.
# A clip that runs over is sped up (ffmpeg atempo, pitch kept) by at most MAX_TEMPO (kept small: speeding up is what
# made reels feel rushed); past that the gate in reelscore.py refuses the reel so the line gets rewritten shorter.
OPEN_CAP, STAKE_CAP, BEAT_CAP, MAX_TEMPO = 3.2, 3.4, 6.0, 1.08


def louder(path):
    """Make the narrator sit clearly on top of the music on a phone speaker: even out the level (gentle compression),
    lift it about 5 dB and catch the peaks with a limiter (the user asked for louder narration, Nov 20)."""
    tmp = path.with_suffix(".loud.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-af",
                    "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,volume=5dB,alimiter=limit=0.95",
                    str(tmp)], check=True)
    tmp.replace(path)


def fit(path, cap):
    d = duration(path)
    if d <= cap:
        return d
    tempo = min(MAX_TEMPO, d / cap)
    tmp = path.with_suffix(".fit.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-filter:a", f"atempo={tempo:.3f}", str(tmp)], check=True)
    tmp.replace(path)
    return duration(path)


def main(plan_path):
    global VOICE_NAME
    plan = json.loads(Path(plan_path).read_text())
    vo_json = Path("out") / plan["id"] / "vo.json"
    vo_json.parent.mkdir(parents=True, exist_ok=True)
    # Kokoro voice rotates by reel (scripts/variety.py) so the channel doesn't sound identical every day;
    # plan["narrator"] pins one, VOICE_FIXED=1 keeps VOICE_NAME.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import variety
    VOICE_NAME = variety.narrator(plan)
    (vo_json.parent / "narrator.txt").write_text(VOICE_NAME)
    print(f"narrator: {VOICE_NAME}")
    say = load_engine()
    if say is None:
        vo_json.unlink(missing_ok=True)
        return
    out_dir = Path("public/vo") / plan["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    clips = []
    for i, scene in enumerate(plan["scenes"]):
        text = spoken(scene)
        if not text:
            continue
        path = out_dir / f"{i + 1}.wav"
        say(text, path)
        louder(path)
        cap = None if scene["type"] == "endCard" else (OPEN_CAP if i == 0 else STAKE_CAP if scene.get("hook") else BEAT_CAP)
        clips.append({"i": i, "src": f"vo/{plan['id']}/{i + 1}.wav", "dur": fit(path, cap) if cap else duration(path)})
        print(f"  scene {i + 1}: {clips[-1]['dur']:.1f}s  {text}")
    vo_json.write_text(json.dumps(clips, indent=2))
    print(f"narration ({ENGINE}): {len(clips)} clips, {sum(c['dur'] for c in clips):.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
