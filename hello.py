#!/usr/bin/env python3
"""A playful multi-language Hello World CLI with zero external dependencies."""

import argparse
import random
import sys
from datetime import datetime

GREETINGS = {
    "en": ("English", "Hello, {name}!"),
    "zh": ("中文", "你好，{name}！"),
    "ja": ("日本語", "こんにちは、{name}！"),
    "ko": ("한국어", "안녕하세요, {name}!"),
    "fr": ("Français", "Bonjour, {name} !"),
    "es": ("Español", "¡Hola, {name}!"),
    "de": ("Deutsch", "Hallo, {name}!"),
    "it": ("Italiano", "Ciao, {name}!"),
    "pt": ("Português", "Olá, {name}!"),
    "ru": ("Русский", "Привет, {name}!"),
    "ar": ("العربية", "مرحباً، {name}!"),
    "hi": ("हिन्दी", "नमस्ते, {name}!"),
}

BANNER = r"""
  _   _      _ _         __        __         _     _ _
 | | | | ___| | | ___    \ \      / /__  _ __| | __| | |
 | |_| |/ _ \ | |/ _ \    \ \ /\ / / _ \| '__| |/ _` | |
 |  _  |  __/ | | (_) |    \ V  V / (_) | |  | | (_| |_|
 |_| |_|\___|_|_|\___( )    \_/\_/ \___/|_|  |_|\__,_(_)
                     |/
"""

COLORS = [
    "\033[96m",  # Cyan
    "\033[95m",  # Magenta
    "\033[94m",  # Blue
    "\033[92m",  # Green
    "\033[93m",  # Yellow
]
RESET = "\033[0m"
BOLD = "\033[1m"


def supports_color() -> bool:
    return sys.stdout.isatty()


def colorize(text: str, code: str) -> str:
    if not supports_color():
        return text
    return f"{code}{text}{RESET}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Greet the world in multiple languages."
    )
    parser.add_argument(
        "-n", "--name", default="World", help="Name to greet (default: World)"
    )
    parser.add_argument(
        "-l",
        "--lang",
        choices=sorted(GREETINGS.keys()),
        default="en",
        help="Language code (default: en)",
    )
    parser.add_argument(
        "-a", "--all", action="store_true", help="Print greetings in all languages"
    )
    parser.add_argument(
        "-r", "--random", action="store_true", help="Pick a random language"
    )
    parser.add_argument(
        "--no-banner", action="store_true", help="Skip printing the ASCII banner"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not args.no_banner:
        print(colorize(BANNER, COLORS[0]))

    if args.all:
        for idx, (code, (label, template)) in enumerate(GREETINGS.items()):
            color = COLORS[idx % len(COLORS)]
            msg = template.format(name=args.name)
            print(f"  [{code}] {label:<10} -> {colorize(msg, color)}")
    else:
        lang = random.choice(list(GREETINGS.keys())) if args.random else args.lang
        label, template = GREETINGS[lang]
        msg = template.format(name=args.name)
        print(colorize(msg, f"{BOLD}{COLORS[3]}"))
        print(f"Language: {label} ({lang}) | Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()
