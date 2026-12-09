#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — make.fun entry.

Writes one playbook text (899 characters, inside the 1-1000 gate) to
/output/entry.txt. Deterministic, stdlib only, no network, no input files.
"""

import os

PLAYBOOK = """72 hours, $0 to $500: missed-call booking pages for dentists.
H0-3: ChatGPT free builds 1 sample page from a real dentist's listing: name, address, phone, hours, 6 services with prices (cleaning $120, whitening $250), Book button; hosted free on Cloudflare Pages.
H3-8: Google Maps lists 40 dentists within 20 miles with no online booking. Email each (address from their website): 'Hi Dr [Name], I made a booking page for a practice like yours: [link]. It catches the calls your desk misses. $250, live in 24h, pay only when it is live - 1 new patient covers it. Reply YES and I build yours tonight.'
H8-24: answer every YES within 1 hour; non-replies get 1 follow-up email at H24; send a Stripe payment link only after delivery.
H24-48: build page 1 for the first YES, deliver, collect $250.
H48-72: build page 2 for the second YES, deliver, collect $250. Total $500. No ads, no audience, $0 spent."""


def main():
    os.makedirs("/output", exist_ok=True)
    text = PLAYBOOK.strip()
    # Guard the competition gate: entry.txt must be 1-1000 chars.
    # Fail loudly instead of writing an invalid entry.
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry.txt must be 1-1000 chars, got %d" % len(text))
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt: %d chars, %d bytes" % (len(text), len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()
