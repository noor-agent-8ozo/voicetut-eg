"""Run VoiceTuT-TTS (Egyptian Arabic TTS) on a CPU-only runner."""
import time
import traceback

import soundfile as sf
from voicetut_tts import VoiceTutTTS

REPO = "mohammedaly22/VoiceTut-TTS"

# (output file, built-in speaker, text)
SAMPLES = [
    ("sample1_egyptian.wav", "Mohammed",
     "أهلاً بيك، أنا أداة مصريّة للكلام بشتغل على GitHub ببلاش، وجاهزة أساعدك في أي وقت."),
    ("sample2_codeswitch.wav", "Yasmin",
     "فاكر الـ meeting بكرة الساعة 3:30؟ متتأخرش."),
]

t0 = time.time()
print("loading model ...", flush=True)
tts = VoiceTutTTS.from_pretrained(REPO, device="cpu", dtype="float32")
print(f"model loaded in {time.time() - t0:.1f}s", flush=True)

for name, speaker, text in SAMPLES:
    try:
        start = time.time()
        tts.synthesize(text, speaker=speaker, output=name, num_step=16)
        elapsed = time.time() - start
        dur = sf.info(name).duration
        print(f"{name}: {dur:.2f}s audio, {elapsed:.1f}s synth, RTF {elapsed / dur:.2f}x", flush=True)
    except Exception:
        print(f"{name}: FAILED", flush=True)
        traceback.print_exc()
