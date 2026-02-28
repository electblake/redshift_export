from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Center, Container, Horizontal, Middle
from textual.theme import Theme
from textual.widgets import (
    Button,
    Footer,
    Label,
    OptionList,
    Static,
    Switch,
    TabbedContent,
    TabPane,
)
from textual.widgets.option_list import Option


RED_THEME_NAME = "redshift-red"
RED_THEME = Theme(
    name=RED_THEME_NAME,
    primary="#c81e1e",
    secondary="#ef4444",
    accent="#f87171",
    foreground="#f8fafc",
    background="#1b0b0b",
    surface="#2a1212",
    panel="#361818",
    success="#22c55e",
    warning="#f59e0b",
    error="#ef4444",
    dark=True,
)


BASE_APP_CSS = """
Screen {
    layout: vertical;
    background: $background;
    color: $foreground;
}

Footer {
    background: $panel;
}

#body {
    height: 1fr;
    padding: 1 2;
}

.card, .pane-card, .surface-card {
    border: round $border;
    background: $surface;
    padding: 1 2;
}

.card-title, .pane-title {
    text-style: bold;
    color: $text-primary;
    margin-bottom: 1;
}

.surface-widget {
    border: round $border-blurred;
    background: $panel;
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

"""


DEFAULT_LAUNCHER_CONFIG: dict[str, object] = {
    "title": "Redshift Export",
    "subtitle": "Select workflow",
    "theme": RED_THEME_NAME,
    "theme_mode": "dark",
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
    if isinstance(loaded.get("theme"), str):
        merged["theme"] = loaded["theme"]
    if loaded.get("theme_mode") in {"dark", "light"}:
        merged["theme_mode"] = loaded["theme_mode"]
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
        background: $background;
    }

    Middle,
    Center {
        background: $background;
    }

    #launcher_list {
        width: 100%;
        height: auto;
        margin-bottom: 0;
    }

    #theme_list {
        width: 100%;
        height: 8;
    }

    .container {
        height: auto;
        width: auto;
        margin-bottom: 1;
    }

    Switch {
        height: auto;
        width: auto;
        border: none;
        padding: 0;
    }

    .label {
        height: 3;
        content-align: center middle;
        width: auto;
    }
    """
    )

    BINDINGS = [
        Binding("enter", "open", "Open"),
        Binding("t", "set_red_theme_default", "Red default"),
        Binding("ctrl+t", "cycle_theme", "Cycle theme"),
        Binding("q", "quit", "Quit"),
        Binding("escape", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        theme_names = sorted(self.available_themes.keys())
        with Container(id="body"):
            with Middle():
                with Center():
                    with Container(id="launcher_card", classes="card"):
                        with TabbedContent(initial="apps"):
                            with TabPane("Apps", id="apps"):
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
                            with TabPane("Theme", id="theme"):
                                yield Horizontal(
                                    Static("Show light themes only:", classes="label"),
                                    Switch(id="theme_mode_switch", animate=False),
                                    classes="container",
                                )
                                yield OptionList(
                                    *(
                                        Option(theme_name, id=theme_name)
                                        for theme_name in theme_names
                                    ),
                                    id="theme_list",
                                    classes="surface-widget",
                                )
        yield Footer()

    def on_mount(self) -> None:
        self.register_theme(RED_THEME)

        selected_theme = LAUNCHER_CONFIG.get("theme")
        if (
            isinstance(selected_theme, str)
            and selected_theme in self.available_themes
            and self.theme != selected_theme
        ):
            self.theme = selected_theme

        launcher_card = self.query_one("#launcher_card", Container)
        launcher_card.styles.border_title = str(
            LAUNCHER_CONFIG.get("title", "Launcher")
        )
        launcher_card.styles.border_subtitle = str(
            LAUNCHER_CONFIG.get("subtitle", "Select app")
        )
        launcher_card.styles.border_title_align = "center"
        launcher_card.styles.border_subtitle_align = "center"

        mode = LAUNCHER_CONFIG.get("theme_mode", "dark")
        is_light = mode == "light"
        self.query_one("#theme_mode_switch", Switch).value = is_light
        self._sync_theme_controls()
        self.query_one("#launcher_list", OptionList).focus()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        if event.option_list.id == "theme_list" and event.option_id:
            self._set_theme(event.option_id)
            return

        if event.option_list.id == "launcher_list":
            self.exit(event.option_id)

    def on_option_list_option_highlighted(
        self, event: OptionList.OptionHighlighted
    ) -> None:
        if event.option_list.id != "theme_list":
            return
        if event.option_id is None:
            return
        self._set_theme(event.option_id)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "open":
            self.action_open()
            return

        if event.button.id == "quit":
            self.exit(None)
            return

    def _set_theme(self, theme_name: str) -> None:
        if theme_name not in self.available_themes:
            return
        if self.theme == theme_name and LAUNCHER_CONFIG.get("theme") == theme_name:
            return
        self.theme = theme_name
        LAUNCHER_CONFIG["theme"] = theme_name
        save_launcher_config(LAUNCHER_CONFIG)
        self._sync_theme_controls()

    def _filtered_theme_names(self) -> list[str]:
        show_light = self.query_one("#theme_mode_switch", Switch).value
        filtered: list[str] = []
        for name, theme in sorted(self.available_themes.items()):
            if theme.dark == (not show_light):
                filtered.append(name)
        return filtered

    def _sync_theme_controls(self) -> None:
        current_theme = self.theme
        show_light = self.query_one("#theme_mode_switch", Switch).value
        current_mode = "light" if show_light else "dark"

        theme_list = self.query_one("#theme_list", OptionList)
        theme_names = self._filtered_theme_names()
        theme_list.clear_options()
        theme_list.add_options(
            Option(theme_name, id=theme_name) for theme_name in theme_names
        )

        if not theme_names:
            return

        if current_theme not in theme_names:
            fallback = theme_names[0]
            self.theme = fallback
            LAUNCHER_CONFIG["theme"] = fallback
            save_launcher_config(LAUNCHER_CONFIG)
            current_theme = fallback

        LAUNCHER_CONFIG["theme_mode"] = current_mode
        save_launcher_config(LAUNCHER_CONFIG)

        for index, theme_name in enumerate(theme_names):
            if theme_name == current_theme:
                theme_list.highlighted = index
                break

    def on_switch_changed(self, event: Switch.Changed) -> None:
        if event.switch.id != "theme_mode_switch":
            return
        self._sync_theme_controls()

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

    def action_cycle_theme(self) -> None:
        theme_names = self._filtered_theme_names()
        if not theme_names:
            return
        current_theme = self.theme
        if current_theme not in theme_names:
            self._set_theme(theme_names[0])
            return
        current_index = theme_names.index(current_theme)
        next_index = (current_index + 1) % len(theme_names)
        self._set_theme(theme_names[next_index])

    def action_set_red_theme_default(self) -> None:
        self.query_one("#theme_mode_switch", Switch).value = False
        self._set_theme(RED_THEME_NAME)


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
