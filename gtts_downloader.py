#!/usr/bin/env python3
"""
Google Translate Text-to-Speech Audio Downloader

This script converts text to speech using Google Translate's TTS service
and saves the audio as an MP3 file.
"""

from gtts import gTTS


def text_to_speech(text: str, lang: str = 'en', slow: bool = False) -> None:
    """
    Convert text to speech and save as an MP3 file.
    The filename is derived from the input text in lowercase.

    Args:
        text: The text to convert to speech
        lang: Language code (e.g., 'en', 'es', 'fr', 'de')
        slow: If True, speak slowly (default: False)
    """
    filename = text.lower() + ".mp3"
    tts = gTTS(text=text, lang=lang, slow=slow)
    tts.save(filename)
    print(f"Audio saved to: {filename}")


def main():
    text = input("Enter the text for audio conversion: ")
    text_to_speech(text)


if __name__ == '__main__':
    main()
