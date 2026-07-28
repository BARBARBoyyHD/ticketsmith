import sys

from ticketsmith.backends import BaseBackend, IssueResult

try:
    from trello import TrelloClient
except ImportError:
    TrelloClient = None


class TrelloBackend(BaseBackend):
    name = "trello"

    def __init__(self, config):
        super().__init__(config)
        if TrelloClient is None:
            print("Error: py-trello not installed.")
            print("Run: pip install ticketsmith[trello]")
            sys.exit(1)
        self.api_key = config["TRELLO_API_KEY"]
        self.token = config["TRELLO_TOKEN"]
        self.board_id = config["TRELLO_BOARD_ID"]
        self._client = None

    def _connect(self):
        if self._client is None:
            self._client = TrelloClient(api_key=self.api_key, token=self.token)
        return self._client

    def _get_board(self):
        client = self._connect()
        try:
            return client.get_board(self.board_id)
        except Exception as e:
            print(f"Error getting Trello board: {e}")
            sys.exit(1)

    def create(self, project, summary, description="", issue_type="Task", priority="Medium", assignee=None):
        board = self._get_board()
        lists = board.list_lists()
        if not lists:
            default_lists = ["To Do", "In Progress", "In Review alpha", "Ready QC", "Done"]
            for name in default_lists:
                board.add_list(name)
            lists = board.list_lists()

        target_list = lists[0]
        card = target_list.add_card(summary, desc=description)

        if assignee:
            members = board.get_members()
            for m in members:
                if assignee.lower() in (m.full_name.lower(), m.username.lower()):
                    card.add_member(m.id)
                    break

        return IssueResult(
            key=card.id,
            url=card.url,
            summary=summary,
            status=target_list.name,
            priority=priority,
        )

    def list(self, project=None, assignee=None, limit=10):
        board = self._get_board()
        cards = board.get_cards()
        lists = {lst.id: lst.name for lst in board.list_lists()}

        results = []
        for card in cards[:limit]:
            list_name = lists.get(card.list_id, "")
            results.append(IssueResult(
                key=card.id,
                url=card.url,
                summary=card.name,
                status=list_name,
                priority="",
            ))
        return results

    def transition(self, issue_key, status):
        client = self._connect()
        board = self._get_board()

        try:
            card = client.get_card(issue_key)
        except Exception as e:
            print(f"Error getting card {issue_key}: {e}")
            sys.exit(1)

        lists = board.list_lists()
        for lst in lists:
            if lst.name.lower() == status.lower():
                card.change_list(lst.id)
                return

        print(f"Error: No list named '{status}' found on Trello board")
        print(f"Available lists: {', '.join(lst.name for lst in lists)}")
        sys.exit(1)
