import sys

from jira import JIRA, JIRAError

from ticketsmith.backends import BaseBackend, IssueResult


class JiraBackend(BaseBackend):
    name = "jira"

    def __init__(self, config):
        super().__init__(config)
        self.url = config["JIRA_URL"]
        self.email = config["JIRA_EMAIL"]
        self.api_token = config["JIRA_API_TOKEN"]
        self._client = None

    def _connect(self):
        if self._client is None:
            try:
                self._client = JIRA(server=self.url, basic_auth=(self.email, self.api_token))
            except JIRAError as e:
                print(f"Error connecting to Jira: {e}")
                sys.exit(1)
        return self._client

    def create(self, project, summary, description="", issue_type="Task", priority="Medium", assignee=None):
        jira = self._connect()
        fields = {
            "project": {"key": project},
            "summary": summary,
            "description": description,
            "issuetype": {"name": issue_type},
        }
        if priority:
            fields["priority"] = {"name": priority}
        if assignee:
            fields["assignee"] = {"name": assignee}

        try:
            issue = jira.create_issue(fields=fields)
            url = f"{self.url}/browse/{issue.key}"
            return IssueResult(
                key=issue.key,
                url=url,
                summary=summary,
                status=issue.fields.status.name,
                priority=priority,
            )
        except JIRAError as e:
            print(f"Error creating issue: {e}")
            sys.exit(1)

    def list(self, project=None, assignee=None, limit=10):
        jira = self._connect()
        jql_parts = []
        if project:
            jql_parts.append(f'project = "{project}"')
        if assignee:
            if assignee.lower() == "me":
                jql_parts.append("assignee = currentUser()")
            else:
                jql_parts.append(f'assignee = "{assignee}"')
        jql = " ORDER BY created DESC"
        if jql_parts:
            jql = " AND ".join(jql_parts) + jql

        try:
            issues = jira.search_issues(jql, maxResults=limit)
            results = []
            for issue in issues:
                priority_field = getattr(issue.fields, "priority", None)
                priority_name = priority_field.name if priority_field else ""
                results.append(IssueResult(
                    key=issue.key,
                    url=f"{self.url}/browse/{issue.key}",
                    summary=issue.fields.summary,
                    status=issue.fields.status.name,
                    priority=priority_name,
                ))
            return results
        except JIRAError as e:
            print(f"Error searching issues: {e}")
            sys.exit(1)

    def transition(self, issue_key, status):
        jira = self._connect()
        try:
            issue = jira.issue(issue_key)
            transitions = jira.transitions(issue)
            for t in transitions:
                if t["name"].lower() == status.lower():
                    jira.transition_issue(issue, t["id"])
                    return
            print(f"Error: No transition found to '{status}'")
            print(f"Available transitions: {', '.join(t['name'] for t in transitions)}")
            sys.exit(1)
        except JIRAError as e:
            print(f"Error transitioning issue: {e}")
            sys.exit(1)
