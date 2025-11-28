#!/usr/bin/env python3
"""
Google Translate Text-to-Speech Audio Downloader

This script converts text to speech using Google Translate's TTS service
and saves the audio as an MP3 file.
"""

import argparse
from gtts import gTTS


def text_to_speech(text: str, lang: str = 'en', output_file: str = 'output.mp3', slow: bool = False) -> None:
    """
    Convert text to speech and save as an MP3 file.

    Args:
        text: The text to convert to speech
        lang: Language code (e.g., 'en', 'es', 'fr', 'de')
        output_file: Output filename (default: output.mp3)
        slow: If True, speak slowly (default: False)
    """
    tts = gTTS(text=text, lang=lang, slow=slow)
    tts.save(output_file)
    print(f"Audio saved to: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description='Download Google Translate text-to-speech audio'
    )
    parser.add_argument(
        'text',
        help='Text to convert to speech'
    )
    parser.add_argument(
        '-l', '--lang',
        default='en',
        help='Language code (default: en). Examples: en, es, fr, de, ja, zh-CN'
    )
    parser.add_argument(
        '-o', '--output',
        default='output.mp3',
        help='Output filename (default: output.mp3)'
    )
    parser.add_argument(
        '-s', '--slow',
        action='store_true',
        help='Speak slowly'
    )

    args = parser.parse_args()
    text_to_speech(args.text, args.lang, args.output, args.slow)


if __name__ == '__main__':
    main()
