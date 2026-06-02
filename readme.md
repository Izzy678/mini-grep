# Mini Find in Python

A command-line file search tool built in Python.

## Features

- Recursive directory traversal
- Filename search
- File content search
- PDF text extraction
- Command-line flags using argparse

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Search filenames:

```bash
python cli.py ~/Desktop/python-test israel --name
```

Search file contents:

```bash
python cli.py ~/Desktop/python-test israel --content
```

Search both:

```bash
python cli.py ~/Desktop/python-test israel --all
```