import sys

import requests

from ticketsmith.backends import BaseBackend, IssueResult


class TaigaBackend(BaseBackend):
    name = "taiga"

    def __init__(self, config):
        super().__init__(config)
        self.url = config["TAIGA_URL"].rstrip("/")
        self.token = config["TAIGA_TOKEN"]
        self.project_id = config["TAIGA_PROJECT_ID"]
        self._headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    def _api(self, method, path, **kwargs):
        url = f"{self.url}/api/v1/{path.lstrip('/')}"
        resp = requests.request(method, url, headers=self._headers, **kwargs)
        try:
            resp.raise_for_status()
        except requests.RequestException as e:
            msg = resp.text[:200] if resp.text else str(e)
            print(f"Taiga API error ({method} {path}): {msg}")
            sys.exit(1)
        return resp.json() if resp.text else None

    def _get_status_id(self, status_name):
        statuses = self._api("GET", f"issue-statuses?project={self.project_id}")
        for s in statuses:
            if s["name"].lower() == status_name.lower():
                return s["id"]
        return None

    def _get_priority_id(self, priority_name):
        priorities = self._api("GET", f"priorities?project={self.project_id}")
        for p in priorities:
            if p["name"].lower() == priority_name.lower():
                return p["id"]
        return None

    def _get_type_id(self, type_name):
        types = self._api("GET", f"issue-types?project={self.project_id}")
        for t in types:
            if t["name"].lower() == type_name.lower():
                return t["id"]
        return None

    def create(self, project, summary, description="", issue_type="Task", priority="Medium", assignee=None):
        statuses = self._api("GET", f"issue-statuses?project={self.project_id}")
        if not statuses:
            print("Error: No issue statuses found in Taiga project.")
            sys.exit(1)

        payload = {
            "project": int(self.project_id),
            "subject": summary,
            "description": description,
            "status": statuses[0]["id"],
        }

        type_id = self._get_type_id(issue_type)
        if type_id:
            payload["type"] = type_id

        priority_id = self._get_priority_id(priority)
        if priority_id:
            payload["priority"] = priority_id

        data = self._api("POST", "issues", json=payload)

        status_name = statuses[0]["name"]
        for s in statuses:
            if s["id"] == data.get("status"):
                status_name = s["name"]
                break

        return IssueResult(
            key=str(data["id"]),
            url=f"{self.url}/project/{project}/issue/{data['id']}",
            summary=summary,
            status=status_name,
            priority=priority,
        )

    def list(self, project=None, assignee=None, limit=10):
        issues = self._api("GET", f"issues?project={self.project_id}")
        statuses = {s["id"]: s["name"] for s in self._api("GET", f"issue-statuses?project={self.project_id}")}
        priorities = {p["id"]: p["name"] for p in self._api("GET", f"priorities?project={self.project_id}")}

        results = []
        for issue in issues[:limit]:
            sid = issue.get("status")
            pid = issue.get("priority")
            results.append(IssueResult(
                key=str(issue["id"]),
                url=f"{self.url}/project/{issue.get('project_slug', '')}/issue/{issue['id']}",
                summary=issue.get("subject", ""),
                status=statuses.get(sid, ""),
                priority=priorities.get(pid, ""),
            ))
        return results

    def transition(self, issue_key, status):
        status_id = self._get_status_id(status)
        if status_id is None:
            statuses = self._api("GET", f"issue-statuses?project={self.project_id}")
            available = [s["name"] for s in statuses]
            print(f"Error: No status '{status}' found in Taiga project")
            print(f"Available statuses: {', '.join(available)}")
            sys.exit(1)
        self._api("PATCH", f"issues/{issue_key}", json={"status": status_id})
