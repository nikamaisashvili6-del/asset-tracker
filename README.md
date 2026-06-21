# IT Asset Inventory Manager

A command-line tool for tracking IT hardware assets, built with Python and SQLite.

Designed for real-world IT operations — manage hostnames, IP addresses, asset types, and status from the terminal with a clean, color-coded interface.

![IT Inventory Demo](screenshot.png)

## Tech Stack

- Python 3
- SQLite (via `sqlite3` standard library)
- [`rich`](https://github.com/Textualize/rich) for terminal table formatting
- `argparse` for CLI design

## Features

- Add, list, search, and delete hardware assets
- Color-coded status: Active (green), Maintenance (yellow), Inactive (red)
- Duplicate IP address protection enforced at database level
- Status validation before any data is written
- Persistent local storage in a single `.db` file

## Installation

```bash
git clone https://github.com/nikamaisashvili6-del/it-inventory.git
cd it-inventory
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Add an asset
```bash
python3 inventory.py add --hostname CLINIC-PC-01 --ip 192.168.1.10 --type Desktop --status Active
```

### List all assets
```bash
python3 inventory.py list
```

### Search by keyword
```bash
python3 inventory.py search Desktop
python3 inventory.py search 192.168
python3 inventory.py search Maintenance
```

### Delete an asset by ID
```bash
python3 inventory.py delete 3
```

### Valid status values
`Active` | `Inactive` | `Maintenance`

## Project Structurecat > README.md << 'EOF'
# IT Asset Inventory Manager

A command-line tool for tracking IT hardware assets, built with Python and SQLite.

Designed for real-world IT operations — manage hostnames, IP addresses, asset types, and status from the terminal with a clean, color-coded interface.

![IT Inventory Demo](screenshot.png)

## Tech Stack

- Python 3
- SQLite (via `sqlite3` standard library)
- [`rich`](https://github.com/Textualize/rich) for terminal table formatting
- `argparse` for CLI design

## Features

- Add, list, search, and delete hardware assets
- Color-coded status: Active (green), Maintenance (yellow), Inactive (red)
- Duplicate IP address protection enforced at database level
- Status validation before any data is written
- Persistent local storage in a single `.db` file

## Installation

```bash
git clone https://github.com/nikamaisashvili6-del/it-inventory.git
cd it-inventory
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Add an asset
```bash
python3 inventory.py add --hostname CLINIC-PC-01 --ip 192.168.1.10 --type Desktop --status Active
```

### List all assets
```bash
python3 inventory.py list
```

### Search by keyword
```bash
python3 inventory.py search Desktop
python3 inventory.py search 192.168
python3 inventory.py search Maintenance
```

### Delete an asset by ID
```bash
python3 inventory.py delete 3
```

### Valid status values
`Active` | `Inactive` | `Maintenance`

## Project Structure
## Background

Built as a portfolio project drawing on real experience managing IT infrastructure at a medical facility. Tracks the same data — hostnames, IPs, asset types, operational status — that would otherwise live in a spreadsheet.
