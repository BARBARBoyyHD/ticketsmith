from dataclasses import dataclass, field


@dataclass
class IssueResult:
    key: str
    url: str
    summary: str
    status: str
    priority: str = ""


class BaseBackend:
    name = "base"

    def __init__(self, config):
        self.config = config
        self.status_start = config.get("STATUS_START", "In Progress")
        self.status_review = config.get("STATUS_REVIEW", "In Review")
        self.status_done = config.get("STATUS_DONE", "Done")
        self.status_blocked = config.get("STATUS_BLOCKED", "Blocked")

    def create(self, project, summary, description="", issue_type="Task", priority="Medium", assignee=None):
        raise NotImplementedError

    def list(self, project=None, assignee=None, limit=10):
        raise NotImplementedError

    def transition(self, issue_key, status):
        raise NotImplementedError
