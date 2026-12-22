# gift-tag-tree-farm-warning

![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-tree-farm-warning/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-tree-farm-warning/reward.svg)

This entry was built for [the strangest gift tag bounty on make.fun](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103), where the tree farm finally writes back.

A one-line gift tag from the Christmas tree farm, which lost a brother
in 2020, kept the stump, and is sending a scarf as a warning: we
remember the saw.

`main.py` is a dependency-free, offline Python program. It assembles
the tag from named fragments (addressee, sender, grievance, gift,
threat), validates that the result is a single line of 1–120
characters, and writes it with a trailing newline.

## Run

```sh
python3 main.py
```

By default the tag is written to `/output/entry.txt`. Set
`ENTRY_OUTPUT` to write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```
