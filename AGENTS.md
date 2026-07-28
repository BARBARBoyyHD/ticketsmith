# ticketsmith — Quick Jira Ticket Creator

ticketsmith is a CLI tool for creating, listing, and transitioning Jira issues
directly from the terminal.

## Project Structure
```
/
├── src/ticketsmith/     — Python package (CLI tool)
├── .env                 — Credentials (JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN)
├── .env.dev             — DO NOT READ
├── .env.staging         — DO NOT READ
├── .env.prod            — DO NOT READ
├── .env.example         — Template for .env (SAFE to read)
├── pyproject.toml       — Package definition
└── AGENTS.md            — opencode instructions (this file)
```

## Trigger
Start any message with `ticketsmith:` to trigger the workflow.

**Examples:**
- `ticketsmith: Create a ticket for fixing login timeout`
- `ticketsmith: create "Fix login timeout" --desc "Users are experiencing 5s delays" --type Bug --priority High --project AUTH`
- `ticketsmith: list`
- `ticketsmith: list --project AUTH`
- `ticketsmith: transition PROJ-123 "In Progress"`

## Commands
All run via the `ticketsmith` CLI:
- `ticketsmith create "<summary>" --desc "..." --type "Task|Bug|Story" --priority "Low|Medium|High|Highest" --project "PROJ" --assignee "user"`
- `ticketsmith list [--project PROJ] [--assignee me] [--limit 10]`
- `ticketsmith transition <issue-key> "<status>"`

## Workflow
1. User says `ticketsmith: <description>`
2. Identify intent: Create / List / Transition
3. Prompt for any missing fields:
   - **create:** summary, description, issue type, priority, project, assignee
   - **list:** project, assignee filter
   - **transition:** issue key, target status
4. Prompt for confirmation before executing
5. Run the appropriate command
6. Summarize the result (issue key, URL, etc.)

## Rules
- Do NOT read .env, .env.dev, .env.staging, .env.prod — only .env.example for reference
- Strictly prohibited from reading any environment files outside .env.example
- Do NOT expose or commit credentials under any circumstances
- Always prompt user for any missing fields before executing
