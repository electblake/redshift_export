from __future__ import annotations

import shlex
import time

from rclone_python import rclone
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal, Vertical, VerticalScroll
from textual.widgets import (
    Button,
    Footer,
    Header,
    Input,
    Label,
    RichLog,
    Select,
    Static,
)

NO_REMOTE = "__no_remote__"
ACTIONS = ("sync", "copy", "move", "check")
VERBOSITY_OPTIONS: list[tuple[str, str]] = [
    ("Default", ""),
    ("Show progress", "--progress"),
    ("Quiet", "--quiet"),
    ("Verbose", "--verbose"),
]


def _format_error(error: BaseException) -> str:
    return f"{type(error).__name__}: {error}"


def _join_remote_path(remote: str, path: str) -> str:
    remote_name = remote.strip()
    if not remote_name.endswith(":"):
        remote_name = f"{remote_name}:"

    suffix = path.strip().lstrip(":")
    return f"{remote_name}{suffix}" if suffix else remote_name


def _format_bytes(value: float | int) -> str:
    size = float(max(0, value))
    units = ["B", "KB", "MB", "GB", "TB"]
    for unit in units:
        if size < 1024 or unit == units[-1]:
            return f"{size:.1f}{unit}"
        size /= 1024
    return f"{size:.1f}TB"


class RcloneGuiApp(App[None]):
    CSS = """
    Screen {
        layout: vertical;
    }

    #body {
        height: 1fr;
        padding: 1 2;
    }

    #app_scroll {
        height: 1fr;
    }

    #app_card {
        width: 1fr;
        height: auto;
        border: round #334155;
        background: #121a24;
        padding: 1;
        layout: vertical;
    }

    #title {
        text-style: bold;
        color: #d4a017;
        margin-bottom: 1;
    }

    .section {
        border: round #334155;
        padding: 1;
        margin-bottom: 1;
        height: auto;
    }

    .row {
        height: auto;
        margin-bottom: 1;
    }

    .field {
        width: 1fr;
        margin-right: 1;
        height: auto;
    }

    .field > Label,
    .field > Input,
    .field > Select {
        width: 1fr;
        height: auto;
    }

    .actions-right {
        width: 100%;
        height: auto;
        align: right middle;
    }

    .actions-right > Button {
        margin-left: 1;
        min-width: 12;
    }

    #command_output {
        margin-bottom: 1;
    }

    #yaml_view {
        height: 10;
        border: round #1f2937;
        margin-bottom: 1;
    }

    #process_log {
        height: 12;
        border: round #1f2937;
    }

    #status_line {
        color: #9ca3af;
        margin-top: 1;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "quit"),
        Binding("ctrl+c", "quit", "quit"),
        Binding("r", "reload_remotes", "reload remotes"),
    ]

    def __init__(self) -> None:
        super().__init__()
        self._loading_remotes = False
        self._job_running = False
        self._generated_yaml = ""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Container(id="body"):
            with VerticalScroll(id="app_scroll"):
                with Vertical(id="app_card"):
                    yield Label("Rclone Job Workflow Generator", id="title")

                    with Vertical(id="general_section", classes="section"):
                        with Horizontal(classes="row"):
                            with Vertical(classes="field"):
                                yield Label("Action")
                                yield Select(
                                    [(action, action) for action in ACTIONS],
                                    value="sync",
                                    allow_blank=False,
                                    id="action",
                                )
                            with Vertical(classes="field"):
                                yield Label("Verbosity")
                                yield Select(
                                    VERBOSITY_OPTIONS,
                                    value="",
                                    allow_blank=False,
                                    id="verbosity",
                                )

                        with Horizontal(classes="row"):
                            with Vertical(classes="field"):
                                yield Label("Source Remote")
                                yield Select(
                                    [("Loading...", NO_REMOTE)],
                                    value=NO_REMOTE,
                                    allow_blank=False,
                                    id="source_remote",
                                )
                            with Vertical(classes="field"):
                                yield Label("Source Path")
                                yield Input(placeholder="folder/path", id="source_path")

                        with Horizontal(classes="row"):
                            with Vertical(classes="field"):
                                yield Label("Destination Remote")
                                yield Select(
                                    [("Loading...", NO_REMOTE)],
                                    value=NO_REMOTE,
                                    allow_blank=False,
                                    id="destination_remote",
                                )
                            with Vertical(classes="field"):
                                yield Label("Destination Path")
                                yield Input(
                                    placeholder="folder/path",
                                    id="destination_path",
                                )

                        with Horizontal(classes="actions-right"):
                            yield Button("Reload Remotes", id="reload_remotes")

                    with Vertical(id="output_section", classes="section"):
                        with Horizontal(classes="actions-right"):
                            yield Button("Generate Command", id="generate_command")
                            yield Button("Generate YAML", id="generate_yaml")
                            yield Button("Copy YAML", id="copy_yaml")
                            yield Button("Run", id="run", variant="primary")

                        yield Label("Command")
                        yield Input(id="command_output", disabled=True)

                        yield Label("YAML")
                        yield RichLog(
                            id="yaml_view", wrap=False, highlight=False, markup=False
                        )

                        yield Label("Execution Output")
                        yield RichLog(
                            id="process_log", wrap=True, highlight=False, markup=False
                        )
                        yield Static("Status: ready", id="status_line")

        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#general_section", Vertical).border_title = "General"
        self.query_one("#output_section", Vertical).border_title = "Run / Output"
        self.query_one("#source_path", Input).focus()
        self.action_reload_remotes()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        if button_id == "reload_remotes":
            self.action_reload_remotes()
            return
        if button_id == "generate_command":
            self._generate_command_output()
            return
        if button_id == "generate_yaml":
            self._generate_yaml_output()
            return
        if button_id == "copy_yaml":
            self.action_copy_yaml()
            return
        if button_id == "run":
            self.action_run_job()

    def action_reload_remotes(self) -> None:
        if self._job_running or self._loading_remotes:
            return

        self._loading_remotes = True
        self.query_one("#reload_remotes", Button).disabled = True
        self._set_status("Status: loading remotes...")
        try:
            remotes = rclone.get_remotes()
            self._finish_reload_remotes(remotes, None)
        except Exception as error:
            self._finish_reload_remotes([], _format_error(error))

    def _finish_reload_remotes(self, remotes: list[str], error: str | None) -> None:
        self._loading_remotes = False
        self.query_one("#reload_remotes", Button).disabled = False

        source_select = self.query_one("#source_remote", Select)
        destination_select = self.query_one("#destination_remote", Select)

        if error:
            self._set_no_remote_options()
            self._set_status(f"Status: failed loading remotes ({error})")
            return

        if not remotes:
            self._set_no_remote_options()
            self._set_status("Status: no remotes found")
            return

        options = [(remote, remote) for remote in remotes]
        source_select.set_options(options)
        destination_select.set_options(options)

        source_select.value = remotes[0]
        destination_select.value = remotes[1] if len(remotes) > 1 else remotes[0]
        self._set_status("Status: remotes loaded")

    def _set_no_remote_options(self) -> None:
        source_select = self.query_one("#source_remote", Select)
        destination_select = self.query_one("#destination_remote", Select)
        source_select.set_options([("No remotes found", NO_REMOTE)])
        destination_select.set_options([("No remotes found", NO_REMOTE)])
        source_select.value = NO_REMOTE
        destination_select.value = NO_REMOTE

    def action_run_job(self) -> None:
        if self._job_running:
            self._set_status("Status: run already in progress")
            return

        payload, error = self._build_payload(validate=True)
        if error or payload is None:
            self._set_status(f"Status: {error or 'invalid configuration'}")
            return

        action, source, destination, args = payload
        self.query_one("#process_log", RichLog).clear()
        self._append_process_line(
            self._command_preview(action, source, destination, args)
        )

        self._job_running = True
        self.query_one("#run", Button).disabled = True
        self._set_status(f"Status: running {action}")
        self.run_worker(
            lambda: self._execute_worker(action, source, destination, args),
            thread=True,
            exclusive=False,
        )

    def _execute_worker(
        self, action: str, source: str, destination: str, args: list[str]
    ) -> None:
        started = time.monotonic()

        def listener(update: dict) -> None:
            sent = int(update.get("sent", 0) or 0)
            total = int(update.get("total", 0) or 0)
            speed = float(update.get("transfer_speed", 0) or 0)
            if total > 0:
                line = f"progress { _format_bytes(sent) } / { _format_bytes(total) } @ { _format_bytes(speed) }/s"
            else:
                line = f"progress { _format_bytes(sent) } @ { _format_bytes(speed) }/s"
            self.call_from_thread(self._append_process_line, line)

        try:
            if action == "sync":
                rclone.sync(
                    source,
                    destination,
                    show_progress=True,
                    listener=listener,
                    args=args,
                )
            elif action == "copy":
                rclone.copy(
                    source,
                    destination,
                    show_progress=True,
                    listener=listener,
                    args=args,
                )
            elif action == "move":
                rclone.move(
                    source,
                    destination,
                    show_progress=True,
                    listener=listener,
                    args=args,
                )
            elif action == "check":
                rclone.check(source, destination, args=args)
            else:
                raise RuntimeError(f"Unsupported action: {action}")

            elapsed = max(0.0, time.monotonic() - started)
            self.call_from_thread(
                self._append_process_line, f"completed in {elapsed:.1f}s"
            )
            self.call_from_thread(self._set_status, "Status: completed")
        except Exception as error:
            self.call_from_thread(self._append_process_line, _format_error(error))
            self.call_from_thread(self._set_status, "Status: failed")
        finally:
            self.call_from_thread(self._finish_run_state)

    def _finish_run_state(self) -> None:
        self._job_running = False
        self.query_one("#run", Button).disabled = False

    def _generate_command_output(self) -> None:
        payload, error = self._build_payload(validate=True)
        if error or payload is None:
            self._set_status(f"Status: {error or 'invalid configuration'}")
            return

        action, source, destination, args = payload
        self.query_one("#command_output", Input).value = shlex.join(
            ["rclone", action, source, destination, *args]
        )
        self._set_status("Status: command generated")

    def _generate_yaml_output(self) -> None:
        payload, error = self._build_payload(validate=True)
        if error or payload is None:
            self._set_status(f"Status: {error or 'invalid configuration'}")
            return

        action, source, destination, args = payload
        command = [
            "rclone",
            action,
            source,
            destination,
            *args,
            "--config",
            "rclone.conf",
        ]

        yaml_lines = [
            "name: Rclone",
            "",
            "on:",
            "  workflow_dispatch:",
            "",
            "jobs:",
            "  rclone:",
            "    runs-on: ubuntu-latest",
            "",
            "    steps:",
            "      - name: Checkout code",
            "        uses: actions/checkout@v2",
            "",
            "      - name: Install rclone",
            "        run: |",
            "          curl https://rclone.org/install.sh | sudo bash",
            "",
            "      - name: Configure Rclone",
            "        run: |",
            "          echo '${{ secrets.RCLONE_CONFIG }}' > rclone.conf",
            "",
            "      - name: Run Rclone job",
            "        run: |",
            f"          {shlex.join(command)}",
        ]

        self._generated_yaml = "\n".join(yaml_lines)
        yaml_view = self.query_one("#yaml_view", RichLog)
        yaml_view.clear()
        yaml_view.write(self._generated_yaml)
        self._set_status("Status: YAML generated")

    def action_copy_yaml(self) -> None:
        if not self._generated_yaml.strip():
            self._set_status("Status: no YAML generated yet")
            return

        try:
            self.copy_to_clipboard(self._generated_yaml)
            self._set_status("Status: YAML copied")
        except Exception as error:
            self._set_status(f"Status: copy failed ({_format_error(error)})")

    def _build_payload(
        self,
        validate: bool,
    ) -> tuple[tuple[str, str, str, list[str]] | None, str | None]:
        action = self.query_one("#action", Select).value
        source_remote = self.query_one("#source_remote", Select).value
        destination_remote = self.query_one("#destination_remote", Select).value
        source_path = self.query_one("#source_path", Input).value.strip()
        destination_path = self.query_one("#destination_path", Input).value.strip()

        if not isinstance(action, str) or action not in ACTIONS:
            return None, "select a valid action"
        if not isinstance(source_remote, str) or source_remote == NO_REMOTE:
            return None, "select a source remote"
        if not isinstance(destination_remote, str) or destination_remote == NO_REMOTE:
            return None, "select a destination remote"

        source = _join_remote_path(source_remote, source_path)
        destination = _join_remote_path(destination_remote, destination_path)

        if validate and source == destination:
            return None, "source and destination must differ"

        args: list[str] = []

        verbosity = self.query_one("#verbosity", Select).value
        if isinstance(verbosity, str) and verbosity:
            args.append(verbosity)

        return (action, source, destination, args), None

    def _command_preview(
        self, action: str, source: str, destination: str, args: list[str]
    ) -> str:
        return shlex.join(["rclone", action, source, destination, *args])

    def _append_process_line(self, line: str) -> None:
        self.query_one("#process_log", RichLog).write(str(line))

    def _set_status(self, message: str) -> None:
        self.query_one("#status_line", Static).update(message)


def main() -> None:
    RcloneGuiApp().run()
