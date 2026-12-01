# voicetut-eg — Egyptian Arabic TTS on free GitHub runners

Wrapper around [VoiceTuT-TTS](https://github.com/MohammedAly22/VoiceTuT-TTS) — an open-source Egyptian-Arabic text-to-speech model (fine-tuned from [OmniVoice](https://github.com/k2-fsa/OmniVoice)) — set up to run on a **CPU-only GitHub Actions runner**. No GPU, no paid service, no API key, no account beyond this one.

## What is here

| File | Purpose |
|---|---|
| `tts.py` | Loads `mohammedaly22/VoiceTut-TTS` on CPU and writes the sample wav files. Edit `SAMPLES` to change the text, the voice, or the number of clips. |
| `.github/workflows/tts.yml` | Installs CPU PyTorch + OmniVoice + `voicetut-tts`, runs `tts.py`, then commits the wav files and `run.log` back to the repo. |
| `sample1_egyptian.wav` | Built-in voice `Mohammed`, plain Egyptian Arabic, 6.46 s. |
| `sample2_codeswitch.wav` | Built-in voice `Yasmin`, Arabic + English code-switching ("الـ meeting بكرة الساعة 3:30"), 2.91 s. |
| `run.log` | Timings and warnings from the last run. |

## Run it again

1. Open the **Actions** tab, pick **Egyptian TTS sample (VoiceTuT-TTS)**, press **Run workflow**.
2. After roughly 4-5 minutes the new wav files land in the repo root, with timings in `run.log`.

## Run the same thing locally (any machine, no GPU)

```bash
python -m venv .venv && source .venv/bin/activate
pip install torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu
pip install "git+https://github.com/k2-fsa/OmniVoice.git"
pip install voicetut-tts
python tts.py
```

## Measured on a free runner (4 vCPU, 16 GB RAM, no GPU)

| Step | Time |
|---|---|
| pip install (torch CPU, OmniVoice, voicetut-tts) | ~40 s |
| Model + audio-tokenizer download and load | 16-125 s |
| 6.46 s of audio, `num_step=16` | 43.6 s (RTF 6.75x) |
| 2.91 s of audio, `num_step=16` | 31.8 s (RTF 10.93x) |

## Notes and limits

- **CPU only.** The package default is `float16` for GPU; on CPU it must be `dtype="float32"` (see `tts.py`), otherwise it is unusably slow.
- Expect a real-time factor of roughly 7-11x: a few seconds of audio takes tens of seconds. GPU inference is far faster (the model card quotes RTF ~1.1 on a T4).
- Each run re-downloads the ~2.5 GB checkpoint plus the audio tokenizer, because runner disks are ephemeral. Caching with `actions/cache` would need about 3 GB of cache budget.
- 19 built-in Egyptian voices (`Mohammed`, `Yasmin`, `Sayed`, `Hanan`, `Karim`, ...) plus zero-shot voice cloning from a few seconds of reference audio; Egyptian Arabic with Arabic/English code-switching.
- Model licence: Apache-2.0. Model card: https://huggingface.co/mohammedaly22/VoiceTut-TTS
