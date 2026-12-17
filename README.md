# World's Worst Alarm Clock: Wake the Cat

Single-frame visual comedy entry with zero text and zero clock numerals: a giant, blissfully sleeping orange tabby cat remains utterly unbothered while a tiny frantic red twin-bell alarm clock bounces beside it clanging cymbals, pouring water from a watering can onto its head, and blasting a brass trumpet into its whiskers.

## Artwork Credits & Disclosure

The base editorial gouache-and-ink illustration (`alarm-cat.png`) was generated with Google Gemini Nano Banana image generation across multiple visual candidates, then selected by visual inspection, cropped full-bleed, and saved as a 24-bit RGB PNG (`704x704`, `<= 1 MiB`) with zero text or numbers.

## Run

```bash
python3 main.py
```

`main.py` locates `alarm-cat.png` relative to its own file path and writes a byte-identical `entry.png` to:

1. `$MAKEFUN_OUTPUT_DIR/entry.png` if `MAKEFUN_OUTPUT_DIR` is set,
2. `/output/entry.png` if `/output` exists,
3. `./output/entry.png` otherwise.

## License

MIT — see [LICENSE](LICENSE).
