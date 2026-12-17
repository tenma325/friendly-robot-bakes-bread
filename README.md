# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/tenma325/friendly-robot-bakes-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/tenma325/friendly-robot-bakes-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Bounty: https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef

**Entry:** A tiny, earnest kitchen robot dusted in flour, proudly holding a hilariously lopsided loaf of sourdough bread.

## Two characters, one joke

The picture is a duet. The robot contributes total sincerity: flour everywhere, hat tilted by effort, both arms raised in the universal posture of a champion. The loaf contributes the comedy, leaning so far to one side that the robot's pride becomes the funniest possible caption for it. Neither half works alone — a crooked loaf on a counter is just bread, and a proud robot holding nothing is just a robot — so the frame keeps the pair centred and lets everything else stay quiet.

## Details that sell the story

The flour is evidence, not decoration: it tells the viewer the baking really happened in this kitchen. The warm, simple background keeps the scene in storybook territory and stops any clutter from competing with the gag. There is no text, no branding and no borrowed character anywhere in the image, and the program supplies the epilogue the still frame cannot: the baker's official statement that the loaf is bowing, and a taste verdict confirming the crumb forgives the geometry.

## How it runs

```bash
python3 main.py
```

The program reads the PNG header to confirm the picture is exactly 1024x1024, then copies `entry.png` byte-for-byte to `/output/entry.png`, so the judged file is bit-identical to the original. At 459,335 bytes it sits comfortably under the 1 MiB gate. It also prints the receipt tag, the flour note, the statement and the verdict.

## Files

- `main.py` - the entry program (Python 3, standard library only)
- `entry.png` - the entry picture (1024x1024)
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT - see `LICENSE` for the full text.

*The loaf is bowing. It is not falling.*
