from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Center, Container, Horizontal, Middle
from textual.widgets import Button, Footer, OptionList
from textual.widgets.option_list import Option


BASE_APP_CSS = """
Screen {
    layout: vertical;
    background: #0c1117;
    color: #e5e7eb;
}

Header {
    background: #111827;
    color: #d4a017;
    text-style: bold;
}

Footer {
    background: #111827;
}

#body {
    height: 1fr;
    padding: 1 2;
}

.card, .pane-card, .surface-card {
    border: round #334155;
    background: #121a24;
    padding: 1 2;
}

.card-title, .pane-title {
    text-style: bold;
    color: #d4a017;
    margin-bottom: 1;
}

.surface-widget {
    border: round #1f2937;
    background: #0f1720;
}

.actions {
    width: 100%;
    height: auto;
    align: center middle;
    margin-top: 1;
}

.actions > Button {
    min-width: 16;
    margin: 0 1;
}

Button.-primary {
    background: #d4a017;
    color: #111111;
    text-style: bold;
}

Button.-primary:hover {
    background: #e1b22f;
    color: #111111;
}

Button.-primary:focus {
    background: #f0c44b;
    color: #111111;
}
"""


DEFAULT_LAUNCHER_CONFIG: dict[str, object] = {
    "title": "Redshift Export",
    "subtitle": "Select workflow",
    "apps": [
        {
            "id": "backup",
            "label": "Redshift Backup",
            "module": "redshift_export.backup",
        },
        {
            "id": "rclone_gui",
            "label": "Rclone GUI",
            "module": "rclone_gui",
        },
    ],
}

REMOVED_APP_IDS = {"move"}


def _merge_apps_with_defaults(loaded_apps: list[object]) -> list[dict[str, object]]:
    merged_apps: list[dict[str, object]] = []
    seen_ids: set[str] = set()

    for app in loaded_apps:
        if not isinstance(app, dict):
            continue
        app_id = app.get("id")
        app_label = app.get("label")
        if not isinstance(app_id, str) or not isinstance(app_label, str):
            continue
        if app_id in REMOVED_APP_IDS:
            continue
        if app_id in seen_ids:
            continue
        merged_apps.append(app)
        seen_ids.add(app_id)

    default_apps = DEFAULT_LAUNCHER_CONFIG.get("apps")
    if not isinstance(default_apps, list):
        return merged_apps

    for default_app in default_apps:
        if not isinstance(default_app, dict):
            continue
        default_id = default_app.get("id")
        default_label = default_app.get("label")
        if not isinstance(default_id, str) or not isinstance(default_label, str):
            continue
        if default_id in REMOVED_APP_IDS:
            continue
        if default_id in seen_ids:
            continue
        merged_apps.append(default_app)
        seen_ids.add(default_id)

    return merged_apps


def _launcher_config_path() -> Path:
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "redshift_export" / "launcher_config.json"


def save_launcher_config(config: dict[str, object]) -> None:
    path = _launcher_config_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(config, indent=2), encoding="utf-8")
    except OSError:
        return


def _load_launcher_config() -> dict[str, object]:
    path = _launcher_config_path()
    if not path.exists():
        save_launcher_config(DEFAULT_LAUNCHER_CONFIG)
        return dict(DEFAULT_LAUNCHER_CONFIG)

    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        save_launcher_config(DEFAULT_LAUNCHER_CONFIG)
        return dict(DEFAULT_LAUNCHER_CONFIG)

    if not isinstance(loaded, dict):
        save_launcher_config(DEFAULT_LAUNCHER_CONFIG)
        return dict(DEFAULT_LAUNCHER_CONFIG)

    merged = dict(DEFAULT_LAUNCHER_CONFIG)
    if isinstance(loaded.get("title"), str):
        merged["title"] = loaded["title"]
    if isinstance(loaded.get("subtitle"), str):
        merged["subtitle"] = loaded["subtitle"]
    if isinstance(loaded.get("apps"), list):
        merged["apps"] = _merge_apps_with_defaults(loaded["apps"])
    return merged


LAUNCHER_CONFIG = _load_launcher_config()


def _apps() -> list[dict[str, object]]:
    apps = LAUNCHER_CONFIG.get("apps")
    if not isinstance(apps, list):
        return []
    valid_apps: list[dict[str, object]] = []
    for app in apps:
        if not isinstance(app, dict):
            continue
        app_id = app.get("id")
        app_label = app.get("label")
        if not isinstance(app_id, str) or not isinstance(app_label, str):
            continue
        if app_id in REMOVED_APP_IDS:
            continue
        if isinstance(app_id, str) and isinstance(app_label, str):
            valid_apps.append(app)
    return valid_apps


def _app_argv(app: dict[str, object]) -> list[str] | None:
    argv = app.get("argv")
    if isinstance(argv, list) and all(isinstance(item, str) for item in argv):
        return argv
    module = app.get("module")
    if isinstance(module, str):
        return [sys.executable, "-m", module]
    return None


class LauncherUI(App[str | None]):
    CSS = (
        BASE_APP_CSS
        + """
    #launcher_card {
        width: 56;
        height: auto;
        background: #0c1117;
    }

    Middle,
    Center {
        background: #0c1117;
    }

    #launcher_list {
        width: 100%;
        height: auto;
        margin-bottom: 0;
    }
    """
    )

    BINDINGS = [
        Binding("enter", "open", "Open"),
        Binding("q", "quit", "Quit"),
        Binding("escape", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        with Container(id="body"):
            with Middle():
                with Center():
                    with Container(id="launcher_card", classes="card"):
                        yield OptionList(
                            *(
                                Option(str(app["label"]), id=str(app["id"]))
                                for app in _apps()
                            ),
                            id="launcher_list",
                            classes="surface-widget",
                        )
                        with Horizontal(classes="actions"):
                            yield Button("Open", id="open", variant="primary")
                            yield Button("Quit", id="quit")
        yield Footer()

    def on_mount(self) -> None:
        launcher_card = self.query_one("#launcher_card", Container)
        launcher_card.styles.border_title = str(
            LAUNCHER_CONFIG.get("title", "Launcher")
        )
        launcher_card.styles.border_subtitle = str(
            LAUNCHER_CONFIG.get("subtitle", "Select app")
        )
        launcher_card.styles.border_title_align = "center"
        launcher_card.styles.border_subtitle_align = "center"
        self.query_one("#launcher_list", OptionList).focus()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        self.exit(event.option_id)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "open":
            selected = self.query_one("#launcher_list", OptionList).highlighted
            if selected is None:
                return
            option = self.query_one("#launcher_list", OptionList).get_option_at_index(
                selected
            )
            self.exit(option.id)
            return

        self.exit(None)

    def action_quit(self) -> None:
        self.exit(None)

    def action_open(self) -> None:
        selected = self.query_one("#launcher_list", OptionList).highlighted
        if selected is None:
            return
        option = self.query_one("#launcher_list", OptionList).get_option_at_index(
            selected
        )
        self.exit(option.id)


def main() -> None:
    selection = LauncherUI().run()
    if not selection:
        return

    selected_app = next((app for app in _apps() if app["id"] == selection), None)
    if selected_app is None:
        return

    argv = _app_argv(selected_app)
    if argv is None:
        return

    subprocess.run(argv, check=False)


if __name__ == "__main__":
    main()
