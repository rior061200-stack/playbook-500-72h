# The 72-Hour Zero-Capital $500 Playbook

[![make.fun](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/c/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/rior061200-stack/playbook-500-72h/rank.svg)](https://make.fun/c/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/rior061200-stack/playbook-500-72h/reward.svg)](https://make.fun/c/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

A program that writes one short playbook — how a solo developer with $0
upfront capital and an AI coding assistant earns a first $500 in 72 hours,
paid on completion — to `/output/entry.txt`.

## The entry

> 72 hours, $0 to $500: missed-call booking pages for dentists.
> H0-3: ChatGPT free builds 1 sample page from a real dentist's listing: name, address, phone, hours, 6 services with prices (cleaning $120, whitening $250), Book button; hosted free on Cloudflare Pages.
> H3-8: Google Maps lists 40 dentists within 20 miles with no online booking. Email each (address from their website): 'Hi Dr [Name], I made a booking page for a practice like yours: [link]. It catches the calls your desk misses. $250, live in 24h, pay only when it is live - 1 new patient covers it. Reply YES and I build yours tonight.'
> H8-24: answer every YES within 1 hour; non-replies get 1 follow-up email at H24; send a Stripe payment link only after delivery.
> H24-48: build page 1 for the first YES, deliver, collect $250.
> H48-72: build page 2 for the second YES, deliver, collect $250. Total $500. No ads, no audience, $0 spent.

(899 characters — inside the competition gate of 1–1000 characters, UTF-8,
plain ASCII, no trailing newline.)

## Why it works

- **One buyer, one pain, one deliverable:** dentists who lose calls their
  front desk misses; a one-page booking page that catches those calls.
- **Every step names the platform, the buyer, the price and the script:**
  ChatGPT free + Cloudflare Pages free, Google Maps for the list of 40
  dentists within 20 miles, email from their website, $250 per page, the
  outreach message quoted word for word, Stripe payment link after delivery.
- **The sums and the timeline add up:** $250 + $250 = $500; hour blocks
  H0-3, H3-8, H8-24, H24-48, H48-72 cover exactly 72 hours; $0 spent.
- **The buyer recoups in one patient:** the script says so — 1 new patient
  covers the $250 — so the price is believable, not a wish.
- **Followable with no audience and no research:** 40 dentists from Google
  Maps, 1 sample page, 1 follow-up rule, 2 YES replies needed out of 40.
- **Economy:** 899 characters, every clause carries a number.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3 only. No dependencies, no network, no secrets.
Writes exactly one playbook of UTF-8 text (no trailing newline) to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
