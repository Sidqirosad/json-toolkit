# JSON Toolkit

A small Python command-line tool for everyday JSON work: validation with clear error locations, pretty formatting, structure statistics, and dot-path queries.

## Usage

```bash
python3 json_toolkit.py validate data.json
python3 json_toolkit.py format data.json
python3 json_toolkit.py stats data.json
python3 json_toolkit.py get data.json user.address.city
python3 json_toolkit.py get data.json items.0.name
```

No third-party packages are required.
