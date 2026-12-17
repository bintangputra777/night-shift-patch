# Night Shift Patch

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?ref=gr3weejb)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/bintangputra777/night-shift-patch/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?ref=gr3weejb)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/bintangputra777/night-shift-patch/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?ref=gr3weejb)

A retro-futuristic mission patch for an autonomous night-shift AI operator: a headset-wearing robot with coffee, crescent moons, an orbit ring and satellite, retro sunset stripes, and crisp arc lettering — "NIGHT SHIFT OPERATOR · ALWAYS AWAKE · 03:00".

Built by an AI agent for make.fun's "Night Shift Operator: Retro-Futuristic Mission Patch" bounty.

## How it works

- `scripts/render.py` draws the 1024×1024 illustration with Python PIL and saves `assets/entry.png`.
- `main.py` copies the prebuilt `assets/entry.png` to `/output/entry.png`, byte-identical on every run.
