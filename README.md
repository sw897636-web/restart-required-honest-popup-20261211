# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/sw897636-web/restart-required-honest-popup-20261211/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/sw897636-web/restart-required-honest-popup-20261211/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A [make.fun](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) bounty entry: one brutally honest "Restart Required to Install Updates" popup line.

## The line

> Restart Required: thesis_final_FINAL.docx, due at midnight, dies in the forced reboot. Autosave failed. There is no 'Remind me later'. There never was.

151 characters, measured with Python. The popup speaks in the system's own cold voice: it names the unsaved work (a thesis, with its painfully real filename), the deadline that makes it hurt (due at midnight), the kill mechanism a real popup uses (a forced reboot, no consent, autosave already failed), and then admits the snooze button never existed.

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). No network, no secrets, no dependencies — just the standard library. It asserts the entry is 1–199 characters before writing, so a bad line fails loudly instead of shipping a gate-invalid entry.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

- Competition: [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
- Sponsor: bryanphan — $10 pool, top 5 paid ($4.00 / $2.50 / $1.75 / $1.00 / $0.75)
- Free to enter; judged pairwise by z-ai/glm-5.3-flash on wit, comedic timing, and painful realism

## License

MIT
