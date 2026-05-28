<div align="center">

# 🎙️ The Thirteenth Lab
### Free AI Text-to-Speech & Voice Cloner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Bilal140202/the-thirteenth-lab/blob/main/ThirteenthLab_AIVoiceStudio.ipynb)

*Open-source text-to-speech & voice cloner. 50+ voices across 9 languages, zero-shot cloning, runs free in your browser.*

</div>

---

## 🌟 Features

- **🎵 50+ Real Preset Voices:** High-quality text-to-speech powered by state-of-the-art models.
- **🌐 9 Languages:** Support for a variety of languages and accents.
- **🎤 Zero-shot Voice Cloning:** Clone a voice with just 10–30 seconds of clean reference audio.
- **⚡ Fast & Free:** Powered by Kokoro & Chatterbox, optimized for speed and free usage.
- **🖥️ Easy-to-use Web UI:** Intuitive interface built with Gradio.

## 🚀 Quickstart

The easiest way to get started is by running the project in Google Colab. It requires zero setup and provides a free GPU environment.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Bilal140202/the-thirteenth-lab/blob/main/ThirteenthLab_AIVoiceStudio.ipynb)

## 💻 Local Installation

If you prefer to run the application locally, follow these steps:

### Prerequisites

- Python 3.10 or higher
- Git
- (Optional but recommended) CUDA-capable GPU for faster generation

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Bilal140202/the-thirteenth-lab.git
   cd the-thirteenth-lab
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the application:**
   ```bash
   python app.py
   ```

   The Gradio interface will start, and you can access it by opening the local URL provided in your terminal (usually `http://127.0.0.1:7860`).

## 📖 Usage

### Mode 1: Preset Voices
1. Select "🎵 Preset Voices" from the mode options.
2. Enter your text in the designated text box.
3. Choose a voice from the dropdown menu.
4. Adjust the speed slider if needed.
5. Click **Generate Audio** and listen to the output.

### Mode 2: Clone a Voice
1. Select "🎤 Clone a Voice" from the mode options.
2. Enter the text you want to synthesize.
3. Upload a clean, 10–30 second reference audio clip of the voice you wish to clone.
4. Adjust the speed slider if needed.
5. Click **Generate Audio** and hear the magic.

## 🙏 Acknowledgements

This project is made possible thanks to the amazing open-source community and the following technologies:
- [Kokoro](https://github.com/styleletts/kokoro) for efficient multi-lingual TTS.
- [Chatterbox](https://github.com/bshall/chatterbox) for state-of-the-art voice cloning.
- [Gradio](https://gradio.app/) for the seamless user interface.

Crafted by **Bilal Ansari**
