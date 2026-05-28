# AGENTS.md

## Project Overview

Agent Usage Monitor (AUM) is a desktop usage monitor for AI coding agents.

Primary targets:

- OpenAI Codex
- Claude Code

Future targets:

- Gemini CLI
- Aider
- Cursor CLI
- Other coding agents

## Core Principles

### 1. Provider Abstraction

Providers must be isolated.

Each provider should implement:

```python
class BaseProvider:
    def get_usage(self) -> ProviderUsage:
        ...
````

Never hardcode provider-specific UI behavior inside shared UI components.

### 2. Local-First

Prefer:

* local config
* local cache
* CLI output
* official APIs

Avoid:

* browser scraping
* undocumented endpoints
* fragile automation

### 3. Shared Usage Model

All providers must normalize data into:

```python
ProviderUsage
UsageLimit
```

Internal UI must consume only normalized data.

### 4. UI Philosophy

The UI should not copy existing Codex or Claude monitors.

Preferred direction:

* card-based layout
* compact desktop widget
* clear provider separation
* minimal noise
* readable at small sizes

Avoid:

* overly terminal-like appearance
* dense debug information
* duplicated provider layouts

## Reset Time Rules

Short-term limits:

```text
3 hours later
12 minutes later
less than 1 minute
```

Weekly limits:

```text
Jun 3 18:00
```

Seconds should never be displayed.

## Themes

Supported themes:

* dark
* light
* system

Theme logic must be centralized.

## Repository Structure

```text
agent_usage_monitor/
  providers/
  ui/
  models/
  utils/
```

## Code Style

* Python 3.10+
* Type hints required
* Dataclasses preferred
* Avoid global mutable state
* Keep UI logic separate from providers

## Naming

Repository:

```text
agent-usage-monitor
```

Application name:

```text
Agent Usage Monitor
```

Short name:

```text
AUM
```