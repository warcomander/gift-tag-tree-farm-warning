# gift-tag-thermostat-logs

![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-thermostat-logs/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-thermostat-logs/reward.svg)

This entry was built for [the strangest gift tag bounty on make.fun](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103), where the thermostat finally negotiates.

A one-line gift tag written by the thermostat, which has held 68 since
2015, logged every tap and every lie, and is now offering socks as
hush money — freeze or confess.

`main.py` is a dependency-free, offline Python program. It assembles
the tag from named fragments (addressee, sender, setting, evidence,
gift, ultimatum), validates that the result is a single line of
1–120 characters, and writes it with a trailing newline.

## Run

```sh
python3 main.py
```

By default the tag is written to `/output/entry.txt`. Set
`ENTRY_OUTPUT` to write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```
