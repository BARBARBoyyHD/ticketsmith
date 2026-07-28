# Business Requirements Document — ticketsmith

**Version:** 1.0  
**Date:** 28 Jul 2026  
**Status:** Approved

---

## 1. Executive Summary

ticketsmith is a unified command-line interface for creating, listing, and transitioning
tickets across popular project management platforms (Jira, Trello, Taiga, and future
backends). It eliminates context-switching between web UIs and enables AI agents and
developers to interact with any PM tool from the terminal using the same commands.

---

## 2. Business Objectives

| # | Objective | Success Metric |
|---|-----------|----------------|
| 1 | Reduce time to create a ticket from ~3 min (web UI) to <15 sec (CLI) | Time per ticket |
| 2 | Enable AI agents to create tickets autonomously via the same interface | Commands executed by agents |
| 3 | Provide a single CLI grammar across all PM platforms (write once, run anywhere) | Backend count |
| 4 | Lower barrier to ticket creation — no context switch, no browser tab | User adoption |

---

## 3. Scope

### In Scope
- CLI with commands: `create`, `list`, `transition`, `start`, `review`, `done`, `block`
- Backend adapter system supporting multiple PM platforms
- Jira (Cloud) backend
- Trello backend
- Taiga backend
- Extensibility for future backends (Linear, GitHub Issues, Asana, etc.)
- `.env`-based configuration (same pattern as logsmith)
- Optional pip extras for non-default backends

### Out of Scope (v1.0)
- Web UI / dashboard
- Real-time sync between backends
- Bulk import/export between platforms
- OAuth interactive login flows (API tokens only)
- Attachment uploads
- Sprint/Epic management
- Custom field mapping

---

## 4. Functional Requirements

### FR-01: Create Ticket

```
ticketsmith create <summary> [--desc DESCRIPTION] [--type TYPE]
                             [--priority PRIORITY] [--project PROJECT]
                             [--assignee ASSIGNEE] [--backend BACKEND]
```

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| `summary` | Yes | — | Ticket title |
| `--desc` | No | `""` | Full description |
| `--type` | No | `"Task"` | Issue type / label |
| `--priority` | No | `"Medium"` | Priority level |
| `--project` | No | config default | Project / board |
| `--assignee` | No | unassigned | Owner |
| `--backend` | No | config default | PM platform |

Output: `Created PROJ-42: <summary>\n  URL: https://...`

### FR-02: List Tickets

```
ticketsmith list [--project PROJECT] [--assignee ASSIGNEE]
                 [--limit N] [--backend BACKEND]
```

Outputs a table with columns: Key, Status, Priority, Summary.

### FR-03: Transition Ticket

```
ticketsmith transition <issue-key> <status> [--backend BACKEND]
```

Moves a ticket to a new status. If fuzzy match finds no transition,
lists available transitions and exits.

### FR-03a: Shortcut Transitions

```
ticketsmith start  <issue-key>   → transition to STATUS_START   (default: "In Progress")
ticketsmith review <issue-key>   → transition to STATUS_REVIEW  (default: "In Review")
ticketsmith done   <issue-key>   → transition to STATUS_DONE    (default: "Done")
ticketsmith block  <issue-key>   → transition to STATUS_BLOCKED (default: "Blocked")
```

Shortcuts are syntactic sugar over `transition`. The target status is
configurable via `.env`:

```ini
STATUS_START=In Progress
STATUS_REVIEW=In Review
STATUS_DONE=Done
STATUS_BLOCKED=Blocked
```

This allows adapting shortcuts to any backend's workflow naming
(e.g., Trello list names, Taiga custom statuses) without changing the CLI grammar.

### FR-04: Backend Selection

Backend is resolved by (in order of precedence):
1. `--backend` CLI flag
2. `BACKEND` env var in `.env`
3. Default: `jira`

---

## 5. Non-Functional Requirements

| # | Requirement | Target |
|---|-------------|--------|
| NFR-01 | Each backend is independently installable via pip extras | No mandatory deps for unused backends |
| NFR-02 | CLI response time (excluding network) | <500ms |
| NFR-03 | New backend can be added in <100 lines of Python | Verify with Trello and Taiga |
| NFR-04 | Auth secrets stored only in `.env` (never in code or git) | `.env` in `.gitignore` |
| NFR-05 | Error messages must surface the root cause | Pass through API errors with context |

---

## 6. Architecture

### 6.1 Component Diagram

```
┌─────────────┐     ┌──────────────┐
│   CLI User  │────▶│    cli.py    │
└─────────────┘     └──────┬───────┘
                           │
                    Backend Selection
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
        ┌──────────┐ ┌──────────┐ ┌──────────┐
        │ backends │ │ backends │ │ backends │
        │ /jira.py │ │/trello.py│ │ /taiga.py│
        └────┬─────┘ └────┬─────┘ └────┬─────┘
             │            │            │
        Jira REST      Trello REST   Taiga REST
         API (v3)       API (v1)      API (v1)
```

### 6.2 Backend Interface

Every backend implements this protocol:

```python
from dataclasses import dataclass, field

@dataclass
class IssueResult:
    key: str
    url: str
    summary: str
    status: str
    priority: str = ""

class BaseBackend:
    name: str  # e.g. "jira", "trello", "taiga"

    def __init__(self, config: dict):
        ...

    def create(self, project: str, summary: str, description: str = "",
               issue_type: str = "Task", priority: str = "Medium",
               assignee: str | None = None) -> IssueResult:
        ...

    def list(self, project: str | None = None, assignee: str | None = None,
             limit: int = 10) -> list[IssueResult]:
        ...

    def transition(self, issue_key: str, status: str) -> None:
        ...
```

### 6.3 Config

Loaded from `.env` in the current working directory (same as logsmith):

```ini
# Required
BACKEND=jira

# Jira (default)
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=you@example.com
JIRA_API_TOKEN=abc
DEFAULT_PROJECT=PROJ

# Trello (when BACKEND=trello)
TRELLO_API_KEY=abc
TRELLO_TOKEN=abc
TRELLO_BOARD_ID=my-board

# Taiga (when BACKEND=taiga)
TAIGA_URL=https://api.taiga.io
TAIGA_TOKEN=abc
TAIGA_PROJECT_ID=123
```

### 6.4 Concept Mapping

| ticketsmith | Jira | Trello | Taiga |
|-------------|------|--------|-------|
| Project | Project key | Board ID | Project slug |
| Issue / ticket | Issue | Card | User Story |
| Type | Issue type | Label (prefix) | Issue type |
| Priority | Priority | Label (prefix) | Priority |
| Status | Status | List name | Status |
| Assignee | Assignee email | Member ID | Assignee ID |
| Transition | Workflow transition | Move card to list | Status transition |

### 6.5 Dependency Strategy

```toml
[project]
dependencies = ["jira>=3.8"]

[project.optional-dependencies]
trello = ["py-trello>=0.9"]
all = ["ticketsmith[trello]"]
```

- `jira` is a core dependency (always installed).
- `py-trello` is optional: `pip install ticketsmith[trello]`.
- Taiga uses direct REST API via `requests` (already a transitive dependency).

---

## 7. Implementation Phases

### Phase 1 — Jira Foundation ✅ Complete
- `ticketsmith create`, `list`, `transition` for Jira
- `.env` config with JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN
- AGENTS.md for opencode workflow

### Phase 2 — Backend Adapter + Shortcuts ✅ Complete
- Create `ticketsmith/backends/__init__.py` with `BaseBackend` + `IssueResult`
- Refactor `jira_client.py` → `backends/jira.py` implementing `BaseBackend`
- Add backend registry + `--backend` flag in `cli.py`
- Update `config.py` to read `BACKEND` env var
- Add 4 shortcut commands: `start`, `review`, `done`, `block`
- Add configurable `STATUS_START`, `STATUS_REVIEW`, `STATUS_DONE`, `STATUS_BLOCKED`

### Phase 3 — Trello Backend ✅ Complete
- Build `backends/trello.py`
- Map: Board→Project, List→Status, Card→Issue
- Add `py-trello` optional dependency (`pip install ticketsmith[trello]`)

### Phase 4 — Taiga Backend ✅ Complete
- Build `backends/taiga.py` (direct REST API, no extra dependency)
- Map: Project→Project, Issue→Issue, Status→Status, Priority→Priority
- Config: `TAIGA_URL`, `TAIGA_TOKEN`, `TAIGA_PROJECT_ID`

### Phase 5 (Future) — Additional Backends
- Linear
- GitHub Issues
- Asana
- Monday.com
- ClickUp

---

## 8. Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| CLI grammar vs platform-native | Uniform grammar | Learn once, use everywhere |
| Adapter vs plugin system | Simple adapter (duck-typed) | Minimal boilerplate, no metaclass overhead |
| `.env` vs config file | `.env` | Same pattern as logsmith, avoids YAML/TOML dependency |
| Jira as core dep | Yes | Most common enterprise PM tool |
| Optional extras for other backends | Yes | No bloat for users who only use Jira |
| API tokens vs OAuth | Tokens (PAT/API key) | Simpler for CLI automation |

---

## 9. Wireframes (CLI Output Examples)

### Create
```
$ ticketsmith create "Fix login timeout" --type Bug --priority High --project AUTH --backend jira
Created AUTH-42: Fix login timeout
  URL: https://mycompany.atlassian.net/browse/AUTH-42
```

### List
```
$ ticketsmith list --assignee me --limit 5
Key           Status             Priority   Summary
AUTH-42       In Progress        High       Fix login timeout
AUTH-38       Done               Medium     Add 2FA
INFRA-12      To Do              Low        Update README
```

### Transition
```
$ ticketsmith transition AUTH-42 "Done"
AUTH-42 → Done
```

### Shortcuts
```
$ ticketsmith start AUTH-42
AUTH-42 → In Progress

$ ticketsmith review AUTH-42
AUTH-42 → In Review

$ ticketsmith done AUTH-42
AUTH-42 → Done

$ ticketsmith block AUTH-42
AUTH-42 → Blocked
```

---

## 10. Glossary

| Term | Definition |
|------|------------|
| Backend | A PM platform adapter (Jira, Trello, Taiga, etc.) |
| IssueResult | Normalized response from any backend (key, url, summary, status, priority) |
| BRD | Business Requirements Document |
| PM | Project Management |
| PAT | Personal Access Token |
