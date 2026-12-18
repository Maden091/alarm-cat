[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Maden091/alarm-cat/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Maden091/alarm-cat/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

# World's Worst Alarm Clock: Wake the Cat

Single-frame visual comedy entry with zero text, zero clock numerals, and zero captions: a colossal, blissfully sleeping orange tabby cat sprawls belly-out with a happy grin, pink blep tongue, and one heavy fluffy paw lazily draped over the brass bell of a tiny scarlet twin-bell alarm clock that is sweating, venting steam, blasting a brass trumpet, beating a marching drum, and pouring a watering can onto the cat's forehead.

## Artwork Credits & Disclosure

The editorial gouache-and-ink illustration (`alarm-cat.png`) was created in v2 using Google Gemini Nano Banana image generation across multiple visual concepts, inspected at full size for anatomical accuracy and instant visual comedy, cropped full-bleed to eliminate paper margins, and saved as a lossless 24-bit RGB PNG (`704x704`, `1,025,646` bytes `<= 1 MiB`) with zero text or numbers.

## Run

```bash
python3 main.py
```

`main.py` resolves `alarm-cat.png` relative to its own script location (independent of current working directory), validates the PNG structure and byte/dimension gates, and writes a byte-identical `entry.png` to:

1. `$MAKEFUN_OUTPUT_DIR/entry.png` when `MAKEFUN_OUTPUT_DIR` is set,
2. `/output/entry.png` when `/output` exists,
3. `./output/entry.png` otherwise.

## License

MIT — see [LICENSE](LICENSE).
