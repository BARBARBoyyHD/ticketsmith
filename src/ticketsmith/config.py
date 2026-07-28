import sys
from pathlib import Path


PROJECT_ROOT = Path.cwd()
ENV_PATH = PROJECT_ROOT / ".env"


def load_config():
    config = {}
    if ENV_PATH.exists():
        for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and "=" in line and not line.startswith("#"):
                key, _, val = line.partition("=")
                if val:
                    config[key.strip()] = val.strip()

    backend = config.get("BACKEND", "jira")

    if backend == "jira":
        missing = [k for k in ["JIRA_URL", "JIRA_EMAIL", "JIRA_API_TOKEN"] if k not in config]
        label = "Jira"
    elif backend == "trello":
        missing = [k for k in ["TRELLO_API_KEY", "TRELLO_TOKEN", "TRELLO_BOARD_ID"] if k not in config]
        label = "Trello"
    elif backend == "taiga":
        missing = [k for k in ["TAIGA_URL", "TAIGA_TOKEN", "TAIGA_PROJECT_ID"] if k not in config]
        label = "Taiga"
    else:
        print(f"Error: Unknown backend '{backend}'. Available: jira, trello, taiga")
        sys.exit(1)

    if missing:
        print(f"Error: Missing required {label} config: {', '.join(missing)}")
        print("Copy .env.example to .env and fill in the values.")
        sys.exit(1)

    return config


def get_backend(config):
    backend_name = config.get("BACKEND", "jira")

    try:
        if backend_name == "jira":
            from ticketsmith.backends.jira import JiraBackend
            return JiraBackend(config)
        elif backend_name == "trello":
            from ticketsmith.backends.trello import TrelloBackend
            return TrelloBackend(config)
        elif backend_name == "taiga":
            from ticketsmith.backends.taiga import TaigaBackend
            return TaigaBackend(config)
    except ImportError as e:
        pkg = str(e).split("'")[1] if "'" in str(e) else "unknown"
        print(f"Error: Missing dependency for '{backend_name}' backend ({pkg}).")
        print(f"Run: pip install ticketsmith[{backend_name}]")
        sys.exit(1)

    print(f"Error: Unknown backend '{backend_name}'. Available: jira, trello, taiga")
    sys.exit(1)
