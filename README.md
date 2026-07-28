```
████████╗██╗ ██████╗██╗  ██╗███████╗████████╗███████╗███╗   ███╗██╗████████╗██╗  ██╗
╚══██╔══╝██║██╔════╝██║ ██╔╝██╔════╝╚══██╔══╝██╔════╝████╗ ████║██║╚══██╔══╝██║  ██║
   ██║   ██║██║     █████╔╝ █████╗     ██║   ███████╗██╔████╔██║██║   ██║   ███████║
   ██║   ██║██║     ██╔═██╗ ██╔══╝     ██║   ╚════██║██║╚██╔╝██║██║   ██║   ██╔══██║
   ██║   ██║╚██████╗██║  ██╗███████╗   ██║   ███████║██║ ╚═╝ ██║██║   ██║   ██║  ██║
   ╚═╝   ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝     ╚═╝╚═╝   ╚═╝   ╚═╝  ╚═╝

                     ⚒ Forge Tickets. Automate Workflow. Ship Faster.
```

# ticketsmith

A unified CLI for creating, listing, and transitioning tickets across project
management platforms. One grammar, any backend.

```
ticketsmith create "Fix login timeout" --type Bug --priority High
ticketsmith list --assignee me
ticketsmith start PROJ-123
ticketsmith done PROJ-123
```

---

## ⚡ Quick Install (Copy-Paste for AI Agents & Users)

Run this entire block in your terminal:

```bash
git clone https://github.com/BARBARBoyyHD/ticketsmith.git && cd ticketsmith
python -m venv .venv
# Activate:
#   Linux/macOS:  source .venv/bin/activate
#   Windows:      .venv\Scripts\activate
pip install -e .[all]
cp .env.example .env
```

Then edit `.env` with your credentials (see [Setup](#setup) below).

---

## Installation

### Optional backends

```bash
# Jira is included by default
pip install -e .[trello]    # Trello support
pip install -e .[taiga]     # Taiga support
pip install -e .[all]       # All backends
```

### Updating

```bash
cd ticketsmith        # or wherever you cloned it
git pull
# pip install -e .    # only needed if dependencies changed
```

When installed with `-e` (editable), pip links directly to your repo.
A `git pull` immediately updates the CLI — no reinstall needed unless
new dependencies were added.

---

## Setup

Copy `.env.example` to `.env` and configure your credentials:

```ini
BACKEND=jira
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=you@example.com
JIRA_API_TOKEN=abc
DEFAULT_PROJECT=PROJ
```

---

## Getting API Keys

### Jira

1. Go to **https://id.atlassian.com/manage-profile/security/api-tokens**
2. Click **Create API token**
3. Give it a name (e.g. `ticketsmith`)
4. Copy the token — it will **not** be shown again
5. Add to `.env`:
   ```ini
   JIRA_URL=https://your-domain.atlassian.net
   JIRA_EMAIL=your-email@example.com
   JIRA_API_TOKEN=pasted-token-here
   DEFAULT_PROJECT=PROJ
   ```
   > `JIRA_URL` is your company's Jira Cloud URL (e.g. `https://company.atlassian.net`).
   > `DEFAULT_PROJECT` is the project key you'll work with most (e.g. `DEV`, `OPS`).

### Trello

1. Go to **https://trello.com/app-key**
2. Under **API Key**, copy your key
3. Under **API Token**, click **Token** → authorize → copy the token
4. Find your **Board ID**: open your board in Trello, the URL looks like `https://trello.com/b/abc12345/board-name` — the `abc12345` is the board ID
5. Add to `.env`:
   ```ini
   BACKEND=trello
   TRELLO_API_KEY=your-api-key
   TRELLO_TOKEN=your-token
   TRELLO_BOARD_ID=abc12345
   ```
   > Install Trello support: `pip install ticketsmith[trello]`

### Taiga

1. Log in to your Taiga instance (e.g. **https://tree.taiga.io** or your company URL)
2. Go to your **user settings** → **API Tokens**
3. Click **New token**, give it a name (e.g. `ticketsmith`)
4. Copy the generated token
5. Find your **Project ID**: open your project in Taiga, the URL looks like `https://tree.taiga.io/project/username/project-name/` — open your browser's network tab or go to **Admin → Project Details** to find the numeric project ID
6. Add to `.env`:
   ```ini
   BACKEND=taiga
   TAIGA_URL=https://api.taiga.io
   TAIGA_TOKEN=your-auth-token
   TAIGA_PROJECT_ID=123
   ```
   > `TAIGA_URL` is your instance URL, **not** the API base.
   > e.g. use `https://tree.taiga.io` (the library appends `/api/v1/`).

---

## Commands

| Command | Description |
|---------|-------------|
| `ticketsmith create <summary>` | Create a new ticket |
| `ticketsmith bulk-create <file>` | Create tickets from a markdown story file |
| `ticketsmith list` | List recent tickets |
| `ticketsmith transition <key> <status>` | Move ticket to any status |
| `ticketsmith start <key>` | Move to "In Progress" (shortcut) |
| `ticketsmith review <key>` | Move to "In Review" (shortcut) |
| `ticketsmith done <key>` | Move to "Done" (shortcut) |
| `ticketsmith block <key>` | Move to "Blocked" (shortcut) |

### Create

```
ticketsmith create "Fix login timeout" \
  --desc "Users experience 5s delays on failed login" \
  --type Bug \
  --priority High \
  --project AUTH \
  --assignee jane@example.com
```

### Bulk Create

Create multiple tickets from a markdown file. Each `## <summary>` block becomes a ticket:

```bash
ticketsmith bulk-create story.md --project PROJ
```

**File format:**

```markdown
## Fix login timeout
Type: Bug
Priority: High
Description: Users experience 5s delays on failed login

## Add 2FA
Type: Story
Priority: Highest
Assignee: jane@example.com
Description: Implement two-factor authentication
```

| Field | Required | Default |
|-------|----------|---------|
| `## <summary>` | Yes | — |
| `Type` | No | `Task` |
| `Priority` | No | `Medium` |
| `Description` | No | (body text after fields) |
| `Project` | No | from `--project` or `.env` |
| `Assignee` | No | unassigned |

The `--project` flag sets a default; per-ticket `Project` overrides it.

### List

```
ticketsmith list --project AUTH --assignee me --limit 10
```

### Transition

```
ticketsmith transition AUTH-42 "In Review"
ticketsmith done AUTH-42
ticketsmith start AUTH-43
```

### Getting a Ticket ID

After `ticketsmith create`, the ticket ID (key) and URL are printed:

```
Created 6a6860fb99bea37c75b0b935: Push Ticket Smith to github
  URL: https://trello.com/c/iL7DpsUv/1-push-ticket-smith-to-github
```

You can use either the **long hex ID** (`6a6860fb99bea37c75b0b935`) or the **short ID from the URL** (`iL7DpsUv`) with `transition`, `start`, `done`, etc.

To see all ticket IDs and their current lists, run:

```
ticketsmith list
```

---

### Backend

```
ticketsmith create "Board task" --backend trello
ticketsmith list --project "My Project" --backend taiga
```

Backend can also be set globally in `.env` via `BACKEND=jira`.

---

## Adding a Backend

Backends live in `src/ticketsmith/backends/`. Implement the `BaseBackend`
protocol and register it in `config.py`:

```python
from ticketsmith.backends import BaseBackend, IssueResult

class MyBackend(BaseBackend):
    name = "mybackend"

    def create(self, project, summary, description="", issue_type="Task",
               priority="Medium", assignee=None) -> IssueResult: ...

    def list(self, project=None, assignee=None, limit=10) -> list[IssueResult]: ...

    def transition(self, issue_key, status) -> None: ...
```

---

## AI Agent Usage

ticketsmith ships with an `AGENTS.md` that configures opencode agents.
Trigger with:

```
ticketsmith: Create a bug for login timeout
ticketsmith: done AUTH-42
ticketsmith: list my open tickets
```

---

## Configuration Reference

| Env Var | Required | Default | Description |
|---------|----------|---------|-------------|
| `BACKEND` | No | `jira` | Active backend |
| `JIRA_URL` | Yes* | — | Jira instance URL |
| `JIRA_EMAIL` | Yes* | — | Jira account email |
| `JIRA_API_TOKEN` | Yes* | — | Jira API token |
| `DEFAULT_PROJECT` | No | `PROJ` | Default project key |
| `STATUS_START` | No | `In Progress` | Target for `start` command |
| `STATUS_REVIEW` | No | `In Review` | Target for `review` command |
| `STATUS_DONE` | No | `Done` | Target for `done` command |
| `STATUS_BLOCKED` | No | `Blocked` | Target for `block` command |

*Required only when `BACKEND=jira`.

---

## Project Structure

```
ticketsmith/
├── src/ticketsmith/
│   ├── __init__.py           # Package metadata
│   ├── __main__.py           # python -m ticketsmith
│   ├── cli.py                # CLI entry point
│   ├── config.py             # .env loader + backend resolver
│   └── backends/
│       ├── __init__.py       # BaseBackend + IssueResult
│       └── jira.py           # Jira adapter
├── docs/
│   └── BRD.md                # Business Requirements Document
├── .env.example              # Configuration template
├── pyproject.toml            # Package definition
├── AGENTS.md                 # opencode agent instructions
└── README.md
```

---

## License

MIT
