# Google Translate Audio Downloader Script

A Python script to download text-to-speech audio using Google Translate's TTS service.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Command Line

```bash
# Basic usage
python gtts_downloader.py "Hello, how are you?"

# Specify language and output file
python gtts_downloader.py "Hola, ¿cómo estás?" -l es -o spanish.mp3

# Slow speech
python gtts_downloader.py "Hello, how are you?" -s -o slow_output.mp3
```

### As a Module

```python
from gtts import gTTS

tts = gTTS(text="Hello, how are you?", lang='en')
tts.save("output.mp3")
```

### Options

| Option | Description |
|--------|-------------|
| `text` | Text to convert to speech (required) |
| `-l, --lang` | Language code (default: en) |
| `-o, --output` | Output filename (default: output.mp3) |
| `-s, --slow` | Speak slowly |

### Supported Languages

Common language codes: `en` (English), `es` (Spanish), `fr` (French), `de` (German), `it` (Italian), `ja` (Japanese), `ko` (Korean), `zh-CN` (Chinese Simplified), `pt` (Portuguese), `ru` (Russian)

For a full list of supported languages, see the [gTTS documentation](https://gtts.readthedocs.io/).
