import argparse
import sys

from ticketsmith import __version__, __description__
from ticketsmith.config import load_config, get_backend
from ticketsmith.parser import parse_file


def cmd_create(args):
    config = load_config()
    backend = get_backend(config)

    summary = args.summary
    description = args.desc or ""
    issue_type = args.issue_type or "Task"
    priority = args.priority or "Medium"
    project = args.project or config.get("DEFAULT_PROJECT", "PROJ")
    assignee = args.assignee or None

    result = backend.create(
        project=project,
        summary=summary,
        description=description,
        issue_type=issue_type,
        priority=priority,
        assignee=assignee,
    )

    print(f"Created {result.key}: {result.summary}")
    print(f"  URL: {result.url}")
    return 0


def cmd_bulk_create(args):
    config = load_config()
    backend = get_backend(config)

    tickets = parse_file(args.file)
    if not tickets:
        print("Error: No tickets found in the file.")
        return 1

    project = args.project or config.get("DEFAULT_PROJECT", "PROJ")

    created = []
    for t in tickets:
        result = backend.create(
            project=t.project or project,
            summary=t.summary,
            description=t.description,
            issue_type=t.issue_type,
            priority=t.priority,
            assignee=t.assignee or None,
        )
        created.append(result)
        print(f"Created {result.key}: {result.summary}")
        print(f"  URL: {result.url}")

    print(f"\nDone. {len(created)} ticket(s) created.")
    return 0


def cmd_list(args):
    config = load_config()
    backend = get_backend(config)

    project = args.project or config.get("DEFAULT_PROJECT")
    assignee = args.assignee
    limit = args.limit or 10

    results = backend.list(project=project, assignee=assignee, limit=limit)

    if not results:
        print("No issues found.")
        return 0

    print(f"{'Key':<12} {'Status':<18} {'Priority':<10} {'Summary'}")
    print("-" * 90)
    for r in results:
        print(f"{r.key:<12} {r.status:<18} {r.priority:<10} {r.summary[:48]}")
    return 0


def _cmd_shortcut(args, status):
    config = load_config()
    backend = get_backend(config)
    backend.transition(args.issue_key, status)
    print(f"{args.issue_key} -> {status}")
    return 0


def cmd_start(args):
    config = load_config()
    backend = get_backend(config)
    return _cmd_shortcut(args, backend.status_start)


def cmd_review(args):
    config = load_config()
    backend = get_backend(config)
    return _cmd_shortcut(args, backend.status_review)


def cmd_done(args):
    config = load_config()
    backend = get_backend(config)
    return _cmd_shortcut(args, backend.status_done)


def cmd_block(args):
    config = load_config()
    backend = get_backend(config)
    return _cmd_shortcut(args, backend.status_blocked)


def cmd_transition(args):
    config = load_config()
    backend = get_backend(config)
    backend.transition(args.issue_key, args.status)
    print(f"{args.issue_key} -> {args.status}")
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="ticketsmith",
        description=f"{__description__} v{__version__}",
    )
    sub = parser.add_subparsers(dest="command")

    p_create = sub.add_parser("create", help="Create a new ticket")
    p_create.add_argument("summary", help="Ticket summary (title)")
    p_create.add_argument("--desc", help="Description / details")
    p_create.add_argument("--type", dest="issue_type", default="Task", help="Issue type (default: Task)")
    p_create.add_argument("--priority", default="Medium", help="Priority (default: Medium)")
    p_create.add_argument("--project", help="Project key (default from .env)")
    p_create.add_argument("--assignee", help="Assignee email or display name")
    p_create.add_argument("--backend", help="PM platform backend (default from .env)")

    p_bulk = sub.add_parser("bulk-create", help="Create tickets from a markdown story file")
    p_bulk.add_argument("file", help="Path to markdown file (.md)")
    p_bulk.add_argument("--project", help="Default project key (overridden per-ticket if specified)")
    p_bulk.add_argument("--backend", help="PM platform backend (default from .env)")

    p_list = sub.add_parser("list", help="List recent tickets")
    p_list.add_argument("--project", help="Filter by project key")
    p_list.add_argument("--assignee", help='Filter by assignee (use "me" for current user)')
    p_list.add_argument("--limit", type=int, default=10, help="Max results (default: 10)")
    p_list.add_argument("--backend", help="PM platform backend (default from .env)")

    p_transition = sub.add_parser("transition", help="Move a ticket to any status")
    p_transition.add_argument("issue_key", help="e.g. PROJ-123")
    p_transition.add_argument("status", help="Target status (e.g. 'In Progress', 'Done')")
    p_transition.add_argument("--backend", help="PM platform backend (default from .env)")

    p_start = sub.add_parser("start", help="Move ticket to 'In Progress' (or configured STATUS_START)")
    p_start.add_argument("issue_key", help="e.g. PROJ-123")
    p_start.add_argument("--backend", help="PM platform backend (default from .env)")

    p_review = sub.add_parser("review", help="Move ticket to 'In Review' (or configured STATUS_REVIEW)")
    p_review.add_argument("issue_key", help="e.g. PROJ-123")
    p_review.add_argument("--backend", help="PM platform backend (default from .env)")

    p_done = sub.add_parser("done", help="Move ticket to 'Done' (or configured STATUS_DONE)")
    p_done.add_argument("issue_key", help="e.g. PROJ-123")
    p_done.add_argument("--backend", help="PM platform backend (default from .env)")

    p_block = sub.add_parser("block", help="Move ticket to 'Blocked' (or configured STATUS_BLOCKED)")
    p_block.add_argument("issue_key", help="e.g. PROJ-123")
    p_block.add_argument("--backend", help="PM platform backend (default from .env)")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 1

    cmds = {
        "create": cmd_create,
        "bulk-create": cmd_bulk_create,
        "list": cmd_list,
        "transition": cmd_transition,
        "start": cmd_start,
        "review": cmd_review,
        "done": cmd_done,
        "block": cmd_block,
    }
    return cmds[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
