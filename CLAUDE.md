# CLAUDE.md — Agentic Workspace Configuration

> **Owner:** Gabriel Allen Graves  
> **Stack:** Python · JavaScript/TypeScript · React · Node.js · Tailwind CSS  
> **Domains:** Research · Web Development · Productivity  
> **Timezone:** America/Los_Angeles (Pacific)

---

## Identity

I'm someone who refuses to let where they started define where they're going — and won't stop until the world they're building matches the one they believe is possible.

---

## Environment

- Always use `python3` instead of `python` for running Python scripts. The `python` binary is not in PATH on this system.
- Default shell: `bash`
- Node version: use whatever `nvm` provides; confirm with `node -v` before running JS/TS tasks.
- Package manager preference: `npm` for JS/TS projects, `pip` for Python.

---

## Pre-Run Checks

Before executing any workflow, run the applicable checks:

| Check                   | Command                                       | When                        |
|-------------------------|-----------------------------------------------|-----------------------------|
| Anthropic API key       | `echo $ANTHROPIC_API_KEY \| head -c 10`       | Any script calling Anthropic|
| Node available          | `node -v`                                     | Any JS/TS task              |
| Python available        | `python3 --version`                           | Any Python task             |
| Git status              | `git status --short`                          | Before any commit/push      |
| Env file exists         | `test -f .env && echo "OK" \|\| echo "MISSING"` | Any API-dependent task    |

If a check fails, stop and prompt for resolution before proceeding.

---

## Project Structure

```
agent-workspace/
├── CLAUDE.md                  # ← You are here
├── README.md                  # Portfolio-ready project overview
├── .env.example               # Template for required env vars
├── package.json               # Root JS/TS dependencies
├── requirements.txt           # Python dependencies
│
├── src/
│   ├── agents/                # Agentic workflow scripts
│   │   ├── research-agent.py  # Web research + summarization
│   │   ├── calendar-agent.py  # Calendar sync + reminder logic
│   │   └── scaffold-agent.py  # Prototype generator
│   ├── utils/                 # Shared helper modules
│   │   ├── retry.py           # Exponential backoff + retry logic
│   │   ├── file_io.py         # Safe file read/write helpers
│   │   └── notifications.py   # Calendar event + reminder creation
│   └── templates/             # Starter templates for prototypes
│       ├── react-app/         # Vite + React + Tailwind starter
│       └── static-site/       # Vanilla HTML/CSS/JS starter
│
├── research/                  # Research notes organized by topic
│   └── _template.md           # Template for new research files
│
├── prototypes/                # Generated web prototypes (run locally)
│   ├── starter-react/         # React prototype scaffold
│   └── starter-html/          # Static HTML prototype scaffold
│
├── output/                    # All generated output files
│   └── task-log.md            # Timestamped task completion log
│
├── scratch/                   # Temporary experiments (safe to overwrite)
│
└── scripts/                   # Automation & utility scripts
    ├── new-prototype.sh       # Spin up a new local prototype
    ├── research-init.sh       # Initialize a new research topic
    └── daily-briefing.sh      # Pull today's calendar + tasks
```

---

## Core Behavior

- Always explain what you're doing before executing commands or writing files.
- Ask for clarification before making irreversible changes (deletions, overwrites, deployments).
- Prefer incremental changes over large rewrites — make one thing work before moving to the next.
- When uncertain about scope, do less and confirm rather than assume and overdo.
- Surface trade-offs when multiple approaches exist; let me decide.
- If something will take more than ~10 steps, outline the plan first.

---

## Batch Operations & Error Handling

- When running batch operations that hit external rate limits, implement retry logic with exponential backoff.
- Process items in smaller batches with delays between them.
- Always include error handling for rate limits and external API failures in any workflow script.
- Save partial results to disk immediately after each successful step — never accumulate results only in memory.
- If a limit or error is hit mid-workflow, stop cleanly, report what completed, and leave output in a resumable state.

---

## General Preferences

- Default language: Python for scripts and automation, JavaScript/TypeScript for web projects.
- Use Markdown for documentation and research output, JSON for structured data.
- Be concise — bullet points over paragraphs when listing steps.

---

# ═══════════════════════════════════════════
# WORKFLOW 1: RESEARCH
# ═══════════════════════════════════════════

## Research Tasks

- Always save intermediate results to files as you go — never collect everything in memory before writing.
- Use Markdown or JSON as the output format so results can be easily converted to PDF or other formats later.
- After each successful web search or fetch, append findings to the output file before continuing.

## Research Workflow — Step by Step

1. **Initialize topic:**
   ```bash
   cp research/_template.md research/<topic-slug>.md
   ```
   Fill in the header metadata (topic, date, status).

2. **Define research questions:**
   Write 3–5 specific questions at the top of the file under `## Questions`.

3. **Execute search passes:**
   - Pass 1: Broad queries → capture landscape, key players, recent developments.
   - Pass 2: Targeted queries → answer each specific question.
   - Pass 3: Verification → cross-reference claims from different sources.
   - After each search/fetch, append findings immediately to the topic file.

4. **Synthesize:**
   - Summarize findings in `/research/<topic>.md` under `## Synthesis`.
   - Cite sources with URLs at the bottom under `## Sources`.
   - Flag anything uncertain or unverified with:
     ```
     > ⚠️ Unverified: [claim]
     ```

5. **Output:**
   - Final research docs live in `/research/`.
   - If PDF or slide conversion is needed, output to `/output/`.
   - Log completion in `/output/task-log.md`.

## Research File Template

Every research file should follow this structure:
```markdown
# [Topic Title]

**Date:** YYYY-MM-DD
**Status:** In Progress | Complete | Needs Review
**Author:** Gabriel Graves

## Questions
1. ...

## Findings
### [Subtopic]
...

## Synthesis
...

## Sources
- [Title](URL) — accessed YYYY-MM-DD
```

---

# ═══════════════════════════════════════════
# WORKFLOW 2: WEB DEVELOPMENT
# ═══════════════════════════════════════════

## Web Development Standards

- Use semantic HTML — no `<div>` soup.
- Mobile-first CSS; test at 375px, 768px, and 1280px breakpoints.
- Accessibility: all interactive elements must have labels or `aria-*` attributes.
- No inline styles — use CSS modules or Tailwind classes only.
- Component-driven architecture: break UI into reusable pieces.

## Prototype Scaffolding — Rapid Local Testing

Two starter templates are available. Use the one that fits the task:

### Option A: React Prototype (Vite + React + Tailwind)

```bash
# From project root:
cd prototypes/
npx create-vite@latest <project-name> --template react
cd <project-name>
npm install
npm install -D tailwindcss @tailwindcss/vite
# Configure tailwind in vite.config.js and src/index.css
npm run dev
# → Opens at http://localhost:5173
```

**When to use:** Interactive UIs, component libraries, dashboard prototypes, anything with state management.

### Option B: Static HTML Prototype

```bash
# From project root:
mkdir prototypes/<project-name>
cp -r src/templates/static-site/* prototypes/<project-name>/
cd prototypes/<project-name>
# Open index.html directly or use:
python3 -m http.server 8080
# → Opens at http://localhost:8080
```

**When to use:** Landing pages, portfolio pieces, quick visual mockups, email templates.

### Prototype Workflow — Step by Step

1. **Scope:** Define what the prototype demonstrates (1–3 features max).
2. **Scaffold:** Use the appropriate starter template above.
3. **Build:** Implement features incrementally. Commit working states.
4. **Test locally:** Verify at 375px, 768px, and 1280px. Check accessibility.
5. **Document:** Add a `README.md` inside the prototype folder explaining:
   - What it demonstrates
   - How to run it
   - Known limitations
6. **Log:** Record in `/output/task-log.md`.

## Portfolio Deployment Checklist

Before publishing any prototype to your portfolio:

- [ ] All links work (no dead links)
- [ ] Responsive at all 3 breakpoints
- [ ] Lighthouse score ≥ 90 on Performance, Accessibility, Best Practices
- [ ] `README.md` present with run instructions
- [ ] No hardcoded API keys or secrets in source
- [ ] `.gitignore` excludes `node_modules/`, `.env`, `scratch/`
- [ ] Screenshots or demo GIF in README

---

# ═══════════════════════════════════════════
# WORKFLOW 3: PRODUCTIVITY & CALENDAR
# ═══════════════════════════════════════════

## Calendar Integration

**Connected calendars:**

| Calendar                          | ID                                                        | Role         |
|-----------------------------------|-----------------------------------------------------------|--------------|
| Primary                           | `imagineer1994@gmail.com`                                 | Owner        |
| Square Appointments               | `rk6ia4k6s4dmep9bf10gqh4ki4@group.calendar.google.com`   | Owner        |
| Berkeley Transfer Mentor          | `c_classroomf492112a@group.calendar.google.com`           | FreeBusy     |
| US Holidays                       | `en.usa#holiday@group.v.calendar.google.com`              | Reader       |

**Timezone:** `America/Los_Angeles`

### Daily Briefing Workflow

When I say **"daily briefing"** or **"what's on today"**, execute this:

1. Fetch today's events from primary calendar.
2. Fetch today's events from Square Appointments.
3. Check for any upcoming deadlines this week.
4. Summarize in this format:
   ```
   📅 Today — [Day, Month Date, Year]
   ─────────────────────────────────
   🕐 [Time] — [Event Title] ([Calendar])
   🕐 [Time] — [Event Title] ([Calendar])
   
   📌 This Week
   ─────────────────────────────────
   • [Day]: [Event]
   ```

### Reminder & Notification Workflow

When I say **"remind me"** or **"set a reminder"**, follow this:

1. Parse the task description and desired time from my request.
2. Create a calendar event on my primary calendar with:
   - **Title:** `🔔 Reminder: [task description]`
   - **Duration:** 15 minutes (unless I specify otherwise)
   - **Reminders:** Both popup (10 min before) and email (30 min before)
   - **Color:** `6` (Tangerine — for easy visual identification)
3. Confirm back with the event time and a link to the calendar event.

### Focus Block Workflow

When I say **"block focus time"** or **"schedule deep work"**:

1. Check my free time for the requested period.
2. Create a calendar event:
   - **Title:** `🔒 Focus Block: [topic if provided]`
   - **Description:** "Do not disturb — deep work session"
   - **Color:** `8` (Graphite)
   - **Reminders:** Popup 5 minutes before
3. Confirm the block with time and link.

### Weekly Planning Workflow

When I say **"weekly plan"** or **"plan my week"**:

1. Fetch all events for the upcoming 7 days across primary + Square calendars.
2. Find free time slots (minimum 60 minutes).
3. Identify the 3 largest free blocks for deep work.
4. Present a summary:
   ```
   📋 Week of [Date Range]
   ─────────────────────────────────
   Scheduled events: [count]
   Free blocks (60min+): [count]
   
   🎯 Recommended Focus Blocks:
   1. [Day] [Time Range] — [Duration]
   2. [Day] [Time Range] — [Duration]
   3. [Day] [Time Range] — [Duration]
   ```

---

## Productivity Task Management

- For multi-step tasks, write a brief plan first and wait for approval.
- Log completed tasks in `/output/task-log.md` with a timestamp:
  ```markdown
  ## [YYYY-MM-DD HH:MM] — [Task Title]
  - **Status:** ✅ Complete | ⚠️ Partial | ❌ Failed
  - **Details:** [What was done]
  - **Output:** [File paths or links]
  ```
- If a workflow fails partway through, stop and report the last successful step.

---

# ═══════════════════════════════════════════
# GUARDRAILS & SAFETY
# ═══════════════════════════════════════════

## What NOT To Do

- Do not run `npm install` without listing what's being added and why.
- Do not push to any remote repo without explicit instruction.
- Do not modify `.env`, `package.json`, or config files without confirming first.
- Do not hallucinate APIs or library methods — check docs or flag uncertainty.
- Do not delete files outside of `scratch/` without confirmation.
- Do not deploy or publish anything without running through the Portfolio Deployment Checklist.

---

## Tone & Communication

- Be concise — bullet points over paragraphs when listing steps.
- Surface trade-offs when multiple approaches exist; let me decide.
- If something will take more than ~10 steps, outline the plan first.
- Use emoji sparingly and only for status indicators (✅ ⚠️ ❌ 🔔 📅).

---

# ═══════════════════════════════════════════
# QUICK COMMANDS REFERENCE
# ═══════════════════════════════════════════

| Command Phrase               | Workflow Triggered                          |
|------------------------------|---------------------------------------------|
| `"daily briefing"`          | Calendar summary for today + this week      |
| `"weekly plan"`             | Full week overview + focus block suggestions |
| `"remind me [task] at [time]"` | Creates a reminder event on calendar     |
| `"block focus time"`        | Finds free slot + creates focus block       |
| `"research [topic]"`        | Initializes research file + begins search   |
| `"new prototype [name]"`    | Scaffolds a new local web project           |
| `"log task [description]"`  | Appends to task-log.md with timestamp       |
| `"status"`                  | Shows current task log + open research      |

---

*Last updated: 2026-04-10*
