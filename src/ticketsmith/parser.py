import re
from dataclasses import dataclass, field


@dataclass
class StoryTicket:
    summary: str
    description: str = ""
    issue_type: str = "Task"
    priority: str = "Medium"
    project: str = ""
    assignee: str = ""


FIELD_ALIASES = {
    "type": "issue_type",
    "issue type": "issue_type",
    "issue_type": "issue_type",
    "priority": "priority",
    "description": "description",
    "desc": "description",
    "project": "project",
    "assignee": "assignee",
}


def _parse_happymonday(text: str) -> list[StoryTicket]:
    tickets = []
    blocks = re.split(r"^###\s+", text, flags=re.MULTILINE)
    for block in blocks:
        block = block.strip()
        if not block:
            continue

        lines = block.splitlines()
        summary = lines[0].strip()
        if not summary or not summary.startswith("US-"):
            continue

        priority = "Medium"
        body_lines = []
        for line in lines[1:]:
            stripped = line.strip()
            priority_match = re.match(
                r"\*\*Priority:\*\*\s*[🔴🟡🟢]\s*(.+)", stripped
            )
            if priority_match:
                prio_text = priority_match.group(1).strip()
                priority_map = {
                    "Must Have": "Highest",
                    "Should Have": "Medium",
                    "Nice to Have": "Low",
                }
                priority = priority_map.get(prio_text, "Medium")
                continue
            body_lines.append(stripped)

        description = "\n".join(body_lines) if body_lines else ""

        ticket = StoryTicket(
            summary=summary,
            description=description,
            issue_type="Story",
            priority=priority,
        )
        tickets.append(ticket)

    return tickets


def parse_markdown_story(text: str) -> list[StoryTicket]:
    if "### US-" in text:
        return _parse_happymonday(text)

    tickets = []
    blocks = re.split(r"^##\s+", text, flags=re.MULTILINE)
    for block in blocks:
        block = block.strip()
        if not block:
            continue

        lines = block.splitlines()
        summary = lines[0].strip()
        if not summary:
            continue

        ticket = StoryTicket(summary=summary)
        body_lines = []
        in_fields = True

        for line in lines[1:]:
            stripped = line.strip()
            if not stripped:
                in_fields = False
                continue

            if in_fields:
                match = re.match(r"^-?\s*\*{0,2}(.+?)\*{0,2}\s*:\s*(.+)\s*$", stripped)
                if not match:
                    match = re.match(r"^-?\s*(.+?)\s*[:=]\s*(.+)\s*$", stripped)
                if match:
                    key = match.group(1).strip().lower()
                    value = match.group(2).strip().strip('"').strip("'")
                    field = FIELD_ALIASES.get(key)
                    if field == "issue_type":
                        ticket.issue_type = value
                    elif field == "priority":
                        ticket.priority = value
                    elif field == "description":
                        ticket.description = value
                    elif field == "project":
                        ticket.project = value
                    elif field == "assignee":
                        ticket.assignee = value
                    else:
                        body_lines.append(stripped)
                    continue
                in_fields = False

            body_lines.append(stripped)

        if body_lines and not ticket.description:
            ticket.description = "\n".join(body_lines)

        tickets.append(ticket)

    return tickets


def parse_file(filepath: str) -> list[StoryTicket]:
    with open(filepath, encoding="utf-8") as f:
        return parse_markdown_story(f.read())
