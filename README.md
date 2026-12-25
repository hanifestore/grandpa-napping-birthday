# Decorated in His Sleep

[![One Image: Grandpa Napping Through His Own Birthday Surprise](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/hanifestore/grandpa-napping-birthday/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/hanifestore/grandpa-napping-birthday/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)

An entry for the
[One Image: Grandpa Napping Through His Own Birthday Surprise](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
bounty on [make.fun](https://make.fun), written by `main.py`.

> Grandpa is fast asleep in his favorite armchair in the middle
> of the room, head back, mouth open mid-snore, newspaper
> sliding off his lap — and a striped party hat already sits
> crooked on his sleeping head: he slept through being
> decorated. Bursting around him, the whole family is frozen
> between shouting and whispering: grandma tiptoes in with the
> lit birthday cake, one finger to her lips; dad is caught
> mid-jump in a silent cheer while mom clamps his shout shut
> with both hands; the kid clutches his balloons, party blower
> stopped inches from grandpa's ear.

Composition follows the judge's order: on-subject first
(sleeper center, cake and balloons ready), funnier second
(calm middle, celebration bursting around), warmer third (the
family shushing itself for him), instantly readable fourth
(big shapes, warm light, no words needed), and one detail
noticed second last (the crooked hat he never felt being put
on).

## How it is written

`main.py` uses only the Python standard library. The picture
ships in this repository as `entry.jpg` (1024x1024 JPEG); the
program reads it, checks it against the gate (whole JPEG,
exactly 1024x1024, at most 1 MiB, expected digest) and writes
it to `/output/entry.png`. No packages, no network, fully
deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 1 MiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
