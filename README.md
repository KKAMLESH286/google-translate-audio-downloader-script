# Google Translate Audio Downloader Script

A Python script to download text-to-speech audio using Google Translate's TTS service.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Running the Script

```bash
python gtts_downloader.py
```

The script will prompt you to enter text. The audio file will be saved with the input text as the filename (in lowercase).

**Example:**
```
Enter the text for audio conversion: Hello
Audio saved to: hello.mp3
```

### As a Module

```python
from gtts import gTTS

text = "Hello"
tts = gTTS(text=text, lang='en')
tts.save(text.lower() + ".mp3")
```

### Supported Languages

Common language codes: `en` (English), `es` (Spanish), `fr` (French), `de` (German), `it` (Italian), `ja` (Japanese), `ko` (Korean), `zh-CN` (Chinese Simplified), `pt` (Portuguese), `ru` (Russian)

For a full list of supported languages, see the [gTTS documentation](https://gtts.readthedocs.io/).
