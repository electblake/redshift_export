from __future__ import annotations

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Center, Container, Horizontal, Middle
from textual.screen import ModalScreen
from textual.widgets import Button, Label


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

.surface-section {
    border: round #1f2937;
    background: #121a24;
    padding: 0 1;
}

.surface-widget {
    border: round #1f2937;
    background: #0f1720;
}

.modal-card {
    border: round #d4a017;
    background: #121a24;
    padding: 1 2;
}

.modal-card-danger {
    border: round #dc2626;
    background: #121a24;
    padding: 1 2;
}

.actions-row {
    width: 100%;
    height: auto;
    align: left middle;
    margin-bottom: 1;
}

.actions-row > * {
    margin-right: 1;
}

.muted {
    color: #9ca3af;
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

.app-grid {
    width: 100%;
    height: 1fr;
}

.card, .pane-card {
    height: 1fr;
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

#confirm_dialog {
    width: 74;
    height: auto;
}

#confirm_title {
    text-style: bold;
    width: 100%;
    content-align: center middle;
    margin-bottom: 1;
}

#confirm_message {
    width: 100%;
    content-align: center middle;
    color: #9ca3af;
    margin-bottom: 1;
}

#confirm_actions {
    width: 100%;
    height: auto;
    align: center middle;
}

#confirm_actions > Button {
    min-width: 14;
    margin: 0 1;
}
"""


def format_exception_details(error: BaseException) -> str:
    lines: list[str] = []
    seen: set[int] = set()
    current: BaseException | None = error
    depth = 0

    while current is not None and id(current) not in seen and depth < 8:
        seen.add(id(current))
        lines.append(f"{type(current).__name__}: {current}")

        response = getattr(current, "response", None)
        if response is not None:
            status_code = getattr(response, "status_code", None)
            if status_code is not None:
                lines.append(f"HTTP status: {status_code}")
            url = getattr(response, "url", None)
            if isinstance(url, str) and url:
                lines.append(f"URL: {url}")

        next_error: BaseException | None = None
        reason = getattr(current, "reason", None)
        if isinstance(reason, BaseException) and id(reason) not in seen:
            next_error = reason
        elif current.__cause__ is not None and id(current.__cause__) not in seen:
            next_error = current.__cause__
        elif current.__context__ is not None and id(current.__context__) not in seen:
            next_error = current.__context__

        current = next_error
        depth += 1

    return "\n".join(lines)


class ConfirmScreen(ModalScreen[bool]):
    CSS = """
    ConfirmScreen {
        background: #0b0f12 75%;
    }
    """

    BINDINGS = [
        Binding("escape", "cancel", "back"),
        Binding("left", "cancel", "back"),
        Binding("backspace", "cancel", "back"),
        Binding("delete", "cancel", "back"),
        Binding("right", "confirm", "next"),
        Binding("enter", "confirm", "next"),
        Binding("n", "confirm", "next"),
    ]

    def __init__(
        self,
        title: str,
        message: str,
        confirm_label: str = "Confirm",
        cancel_label: str = "Cancel",
    ) -> None:
        super().__init__()
        self._title = title
        self._message = message
        self._confirm_label = confirm_label
        self._cancel_label = cancel_label

    def compose(self) -> ComposeResult:
        with Middle():
            with Center():
                with Container(id="confirm_dialog", classes="modal-card"):
                    yield Label(self._title, id="confirm_title")
                    yield Label(self._message, id="confirm_message")
                    with Horizontal(id="confirm_actions"):
                        yield Button(self._confirm_label, id="confirm_yes", variant="primary")
                        yield Button(self._cancel_label, id="confirm_no")

    def on_mount(self) -> None:
        self.query_one("#confirm_yes", Button).focus()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.dismiss(event.button.id == "confirm_yes")

    def action_confirm(self) -> None:
        self.dismiss(True)

    def action_cancel(self) -> None:
        self.dismiss(False)
