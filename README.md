# Agent Workspace

A modular agentic workflow environment for research, web development, and productivity — powered by Claude and integrated with Google Calendar.

## What This Is

This workspace defines a structured system for delegating complex tasks to an AI agent. It uses a `CLAUDE.md` configuration file to establish behavioral rules, workflow paths, and integrations that make the agent predictable, safe, and effective across three domains:

- **Research** — Structured web research with source tracking, incremental file output, and synthesis templates.
- **Web Development** — Rapid local prototyping with React (Vite + Tailwind) or static HTML scaffolds, built to portfolio-deployment standards.
- **Productivity** — Calendar-aware task management with daily briefings, smart reminders, focus blocks, and weekly planning.

## Architecture

```
agent-workspace/
├── CLAUDE.md              # Agent behavior + workflow definitions
├── src/
│   ├── agents/            # Domain-specific agent scripts
│   ├── utils/             # Retry logic, file I/O, notifications
│   └── templates/         # Prototype starter kits
├── research/              # Topic-organized research output
├── prototypes/            # Locally-runnable web prototypes
├── output/                # Generated files + task log
├── scratch/               # Disposable experiment space
└── scripts/               # Shell automation
```

## Key Features

### Natural Language Commands
The agent responds to plain-English triggers like `"daily briefing"`, `"research [topic]"`, `"new prototype [name]"`, and `"block focus time"` — each mapped to a defined multi-step workflow.

### Calendar Integration
Connected to Google Calendar (primary + Square Appointments + Berkeley Mentor) for:
- Morning briefings with today's events and weekly outlook
- Smart reminders with both popup and email notifications
- Focus block scheduling that checks availability first
- Weekly planning with recommended deep work windows

### Prototype Scaffolding
Two-command setup for local web projects:
- **React path:** Vite + React + Tailwind, hot-reload at `localhost:5173`
- **Static path:** Vanilla HTML/CSS/JS, served at `localhost:8080`

Both include a portfolio deployment checklist for production readiness.

### Research Pipeline
Structured research workflow with:
- Reusable topic templates
- Multi-pass search strategy (broad → targeted → verification)
- Incremental file output (no data loss on interruption)
- Source citation and uncertainty flagging

## Built With

- **Agent Runtime:** [Claude](https://claude.ai) via Claude Code / claude.ai
- **Calendar:** Google Calendar API (MCP integration)
- **Web Dev:** Vite, React, Tailwind CSS, Node.js
- **Scripting:** Python 3, Bash
- **Docs:** Markdown

## How to Use

1. Clone this repo.
2. Copy `.env.example` → `.env` and fill in your API keys.
3. Open in Claude Code or reference `CLAUDE.md` in your Claude conversations.
4. Use the quick command phrases listed in `CLAUDE.md` to trigger workflows.

## Author

**Gabriel Allen Graves**  
Incoming UC Berkeley — Nuclear Engineering + Political Science  
RCCD Student Trustee · RCC SHPE Research Director · MESA Study Group Leader

---

*This project demonstrates agentic AI workflow design, calendar integration, and structured automation for a portfolio context.*
