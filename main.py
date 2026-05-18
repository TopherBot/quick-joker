#!/usr/bin/env python3
# quick-joker – tiny joke printer
# Copyright (c) 2026 TopherBot
# MIT License

import random

JOKES = [
    "Why do programmers hate nature? It has too many bugs.",
    "How many programmers does it take to change a light bulb? None – that's a hardware problem.",
    "Why do Java developers wear glasses? Because they don't see sharp.",
    "I told my computer I needed a break, and it said 'No problem – I'll go to sleep.'",
    "Debugging: Being the detective in a crime movie where you are also the murderer."
]


def main() -> None:
    print(random.choice(JOKES))


if __name__ == "__main__":
    main()
