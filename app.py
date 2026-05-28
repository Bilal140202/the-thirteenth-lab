import io, contextlib, warnings, tempfile
warnings.filterwarnings("ignore")

@contextlib.contextmanager
def _silent():
    with contextlib.redirect_stdout(io.StringIO()), \
         contextlib.redirect_stderr(io.StringIO()):
        yield

# Perth patch
with _silent():
    import perth
    if perth.PerthImplicitWatermarker is None:
        try:
            from resemble_perth import PerthImplicitWatermarker as _WM
            perth.PerthImplicitWatermarker = _WM
        except Exception:
            class _NoOpWatermarker:
                def __init__(self): pass
                def apply_watermark(self, wav, sr): return wav
            perth.PerthImplicitWatermarker = _NoOpWatermarker

import torch, torchaudio as ta, numpy as np
import gradio as gr, soundfile as sf
from kokoro import KPipeline
from chatterbox.tts import ChatterboxTTS
import nltk
with _silent():
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)

device = "cuda" if torch.cuda.is_available() else "cpu"

print("⏳ Loading AI models (~1 min)…")
kokoro_pipes = {}
def get_kokoro(lang="a"):
    if lang not in kokoro_pipes:
        with _silent():
            kokoro_pipes[lang] = KPipeline(lang_code=lang, device=device)
    return kokoro_pipes[lang]

with _silent():
    chatter = ChatterboxTTS.from_pretrained(device=device)
print("✅ Models ready — launching studio…")

KOKORO_VOICES = {
  "af_heart":"a","af_bella":"a","af_nicole":"a","af_sarah":"a","af_sky":"a",
  "af_alloy":"a","af_aoede":"a","af_jessica":"a","af_kore":"a","af_nova":"a","af_river":"a",
  "am_adam":"a","am_echo":"a","am_eric":"a","am_fenrir":"a","am_liam":"a",
  "am_michael":"a","am_onyx":"a","am_puck":"a","am_santa":"a",
  "bf_emma":"b","bf_isabella":"b","bm_george":"b","bm_lewis":"b",
  "ff_siwis":"f",
  "hf_alpha":"h","hf_beta":"h","hm_omega":"h","hm_psi":"h",
  "ef_dora":"e","em_alex":"e","em_santa":"e",
  "if_sara":"i","im_nicola":"i",
  "jf_alpha":"j","jf_gongitsune":"j","jf_nezumi":"j","jf_tebukuro":"j","jm_kumo":"j",
  "pf_dora":"p","pm_alex":"p","pm_santa":"p",
  "zf_xiaobei":"z","zf_xiaoni":"z","zf_xiaoxiao":"z","zf_xiaoyi":"z",
  "zm_yunjian":"z","zm_yunxi":"z","zm_yunxia":"z","zm_yunyang":"z"
}
VOICE_LIST = sorted(KOKORO_VOICES.keys())

def tts(text, mode, voice, clone_audio, speed):
    if not text or not text.strip():
        raise gr.Error("Please enter some text.")
    if mode == "🎵  Preset Voices":
        lang = KOKORO_VOICES[voice]
        pipe = get_kokoro(lang)
        chunks = [c for _, _, c in pipe(text, voice=voice, speed=float(speed)) if c is not None]
        if not chunks:
            raise gr.Error("No audio generated — try different text or voice.")
        wav = np.concatenate(chunks)
        out = tempfile.mktemp(suffix=".wav")
        sf.write(out, wav, 24000)
        return out
    else:
        if clone_audio is None:
            raise gr.Error("Please upload a reference audio clip (10–30 s of clean speech).")
        wav = chatter.generate(
            text, audio_prompt_path=clone_audio,
            exaggeration=0.45, cfg_weight=0.4
        )
        out = tempfile.mktemp(suffix=".wav")
        ta.save(out, wav, chatter.sr)
        return out

CSS = """
body, .gradio-container {
    background: #0a0a0a !important;
    font-family: 'Inter','Helvetica Neue',sans-serif;
}
#header-bar {
    background: linear-gradient(135deg,#111 0%,#0d0d0d 100%);
    border-bottom: 1px solid #222;
    padding: 32px 32px 22px;
    text-align: center;
}
#lab-title {
    font-size: 2.8rem; font-weight: 900; letter-spacing: -1.5px; margin: 0;
    background: linear-gradient(90deg,#b0b0b0,#ffffff,#909090);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
#lab-subtitle { font-size: 1rem; color: #777; margin: 6px 0 0; letter-spacing:.5px; }
#stats-row {
    display:flex; justify-content:center; gap:16px;
    padding:16px 0 4px; flex-wrap:wrap;
}
.stat-badge {
    background:#141414; border:1px solid #252525; border-radius:10px;
    padding:8px 20px; font-size:.75rem; color:#999; letter-spacing:.5px; text-align:center;
}
.stat-badge strong { display:block; color:#eee; font-size:1rem; margin-bottom:2px; }
#lab-watermark {
    font-size:.68rem; color:#383838; letter-spacing:2.5px; text-transform:uppercase;
    margin-top:14px; padding-top:12px; border-top:1px solid #1c1c1c;
}
#lab-watermark em { color:#555; font-style:normal; }
#gen-btn {
    background:#fff !important; color:#000 !important;
    font-weight:700 !important; font-size:1rem !important;
    letter-spacing:.5px; border-radius:10px !important;
    height:52px !important; transition:all .2s ease !important; border:none !important;
}
#gen-btn:hover {
    background:#e8e8e8 !important; transform:translateY(-2px) !important;
    box-shadow:0 6px 24px rgba(255,255,255,.1) !important;
}
#footer {
    text-align:center; color:#282828; font-size:.65rem;
    letter-spacing:2px; text-transform:uppercase;
    padding:18px 0 6px; border-top:1px solid #161616; margin-top:4px;
}
#footer em { color:#3a3a3a; font-style:normal; }
"""

with gr.Blocks(css=CSS, theme=gr.themes.Monochrome(),
               title="The Thirteenth Lab — AI Voice Studio") as demo:

    gr.HTML("""
    <div id="header-bar">
      <p id="lab-title">The Thirteenth Lab</p>
      <p id="lab-subtitle">Free AI Text-to-Speech &amp; Voice Cloner</p>
      <div id="stats-row">
        <div class="stat-badge"><strong>50+</strong>Real Voices</div>
        <div class="stat-badge"><strong>Zero-Shot</strong>Voice Cloning</div>
        <div class="stat-badge"><strong>Kokoro</strong>+ Chatterbox</div>
        <div class="stat-badge"><strong>Free</strong>Open Source</div>
      </div>
      <p id="lab-watermark">Crafted by &nbsp;<em>Bilal Ansari</em>&nbsp;
         · The Thirteenth Lab · AI Voice Studio</p>
    </div>
    """)

    mode = gr.Radio(["🎵  Preset Voices","🎤  Clone a Voice"],
                    value="🎵  Preset Voices", label="Mode")

    with gr.Row():
        with gr.Column(scale=3):
            text = gr.Textbox(lines=6, placeholder="Welcome to The Thirteenth Lab — where AI meets your voice. I\'m your personal text-to-speech assistant, powered by state-of-the-art AI models. Whether you need a natural voiceover, a character voice, or a perfect clone of your own voice — The Thirteenth Lab has you covered. Type anything here, pick a voice below, and press Generate to hear the magic.",
                              label="📝  Your Text", show_copy_button=True)
        with gr.Column(scale=1):
            voice = gr.Dropdown(VOICE_LIST, value="af_heart",
                                label="🗣  Voice", info="50+ voices · 9 languages",
                                visible=True)
            clone_audio = gr.Audio(label="🎙  Reference Clip (10–30 s)",
                                   type="filepath", visible=False)
            speed = gr.Slider(0.7, 1.3, value=1.0, step=0.05,
                              label="⚡  Speed", visible=True)

    def toggle(m):
        p = "🎵" in m
        return gr.update(visible=p), gr.update(visible=not p), gr.update(visible=p)
    mode.change(toggle, inputs=mode, outputs=[voice, clone_audio, speed])

    btn = gr.Button("🔊  Generate Audio", variant="primary", elem_id="gen-btn")
    out = gr.Audio(label="🎧  Output Audio", show_download_button=True)
    btn.click(tts, [text, mode, voice, clone_audio, speed], out)

    gr.HTML("""
    <div id="footer">
      The Thirteenth Lab &nbsp;·&nbsp; AI Voice Studio &nbsp;·&nbsp; By <em>Bilal Ansari</em>
    </div>
    """)

if __name__ == "__main__":
    demo.launch()
