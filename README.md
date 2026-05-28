# Agent Usage Monitor (AUM)

<p align="right">
  <a href="./README.md">English</a> |
  <a href="./README.ja.md">日本語</a>
</p>

<p align="center">
  Monitor Claude Code and OpenAI Codex usage from your desktop.
</p>


<p align="center">
  <img src="https://img.shields.io/github/v/release/tomgly/agent-usage-monitor">
  <img src="https://img.shields.io/github/downloads/tomgly/agent-usage-monitor/total">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg">
  <img src="https://img.shields.io/badge/python-3.10%2B-blue">
</p>

## Features

- Unified usage monitor for:
  - OpenAI Codex
  - Claude Code
- Desktop widget / tray UI
- Light / Dark / System themes
- Relative reset times
- Multi-provider support
- Local-first design

## Supported Providers

| Provider | Status |
|---|---|
| Codex | Supported |
| Claude Code | Supported |

## Screenshots

Coming soon.

## Installation

```bash
git clone https://github.com/tomgly/agent-usage-monitor
cd agent-usage-monitor
pip install -r requirements.txt
````

## Usage

```bash
python main.py
```

## Provider Notes

### Codex

Usage data is retrieved using:

* `~/.codex/auth.json`
* Official Codex usage endpoints
* Local Codex session files as fallback

### Claude Code

Usage data is retrieved from:

```bash
claude /usage
```

## License

MIT
