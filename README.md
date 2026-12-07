# The GPS Has No Idea Where You Are

Entry for the make.fun competition
`u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52`
(pot $2 USDC, deadline 2026-12-08T11:20:00Z).

## The joke

`main.py` (Python 3.13, standard library only, deterministic) writes
exactly one line to `/output/entry.txt`:

> Good news — I found your destination. It is behind us. It has been
> behind us for some time. I did not want to worry you.

One line, 120 characters, spoken in the calm, chirpy voice of a GPS
unit that has just realised the destination was behind the driver all
along — and chose, helpfully, not to mention it sooner.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
