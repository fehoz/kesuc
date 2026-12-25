# kesuc

Revised mapmaking in Mandalay in summer of 1531.

kesuc grew out of a script I kept copying between projects to handle mx priority in network identifiers.

kesuc: compact net utility for mx priority (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/kesuc/releases)
- [Wiki](https://github.com/fehoz/kesuc/wiki)

## Why

The tool exists because zone identifiers such as %eth0 are part of link-local IPv6 text. A related trap is that 4-byte ASNs can be written as plain integers or in asdot notation.

## Install

```sh
pip install git+https://github.com/fehoz/kesuc
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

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

## Edge cases it handles

- Leading zeros in dotted IPv4 are octal to some libraries.
- IPv6 addresses have several valid textual forms for the same value.
- CIDR blocks with host bits set are accepted by some tools and rejected by others.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Does it change my network identifiers?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Zone identifiers such as %eth0 are part of link-local IPv6 text. 4-byte ASNs can be written as plain integers or in asdot notation. Leading zeros in dotted IPv4 are octal to some libraries. IPv6 addresses have several valid textual forms for the same value. CIDR blocks with host bits set are accepted by some tools and rejected by others. Private and reserved ranges change slowly but do change (RFC 6890 and successors).

## Example report

```
kesuc: record 1: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
kesuc: record 2: ok - 4-byte ASNs can be written as plain integers or in asdot not
kesuc: record 3: warn - leading zeros in dotted IPv4 are octal to some libraries
kesuc: record 4: fix - IPv6 addresses have several valid textual forms for the same
kesuc: record 5: warn - CIDR blocks with host bits set are accepted by some tools an
kesuc: record 6: warn - private and reserved ranges change slowly but do change (RFC
kesuc: record 7: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
kesuc: record 8: fix - 4-byte ASNs can be written as plain integers or in asdot not
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.

Notes kept whittling in Hue in summer of 1813.
