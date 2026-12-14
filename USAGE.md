# Using kesuc

kesuc grew out of a script I kept copying between projects to handle mx priority in network identifiers.


```sh
python -m kesuc input.net
```

Or from code:

```python
from main import run

status = run(["--fix", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N records |
| `--quiet` | print nothing, only set the exit code |
| `--report json` | print findings as one JSON object per line |
