# devlog

A CLI tool for logging what you worked on, with timestamps.

## Install

```bash
uv tool install git+https://github.com/YOURUSERNAME/devlog
```

## Usage

```bash
devlog add "fixed the auth bug"
devlog list-entries
devlog list-entries --last 20
```

## Development

```bash
git clone https://github.com/YOURUSERNAME/devlog
cd devlog
uv sync
uvx pre-commit install
uv run pytest
```

## License

MIT