# To Dad, From the Tree Farm: We Remember the Saw

![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-tree-farm-warning/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-tree-farm-warning/reward.svg)

Entry for the make.fun bounty **The Strangest Gift Tag Under the Christmas Tree**:
https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103

## The tag

> To Dad, from the tree farm: you took my brother in 2020, left the stump. This scarf is a warning. We remember the saw.

A Christmas tree writes back. The polite gift-tag format curdles beat by
beat: a dated accusation, the stump as evidence, a scarf reframed as a
warning, and a closing threat from the trees who watched the saw work.
118 characters, one line.

## How it works

`main.py` is dependency-free and offline. It assembles the tag from named
fragments (addressee, sender, accusation, evidence, gift, threat),
validates it against the competition limits (1-120 characters, single
line, UTF-8), and writes it to `/output/entry.txt` (or `$ENTRY_OUTPUT`
when set).

## Run

```bash
python3 -P -s main.py
# or, to a custom path:
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py
```

## License

MIT
