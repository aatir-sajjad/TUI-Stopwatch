from textual.app import App, ComposeResult
from textual import on
from textual.containers import ScrollableContainer
from textual.reactive import reactive
from textual.widgets import Button, Footer, Header, Static


class TimeDisplay(Static):

    time_elapsed = reactive(0)


class StopwatchWidget(Static):

    @on(Button.Pressed, "#start")
    def start_stopwatch(self) -> ComposeResult:
        self.add_class("Started")

    @on(Button.Pressed, "#stop")
    def stop_stopwatch(self) -> ComposeResult:
        self.remove_class("Started") 

    def compose(self) -> ComposeResult:
        yield Button("Start", variant="success", id="start")
        yield Button("Stop", variant="error", id="stop")
        yield Button("Resume", variant="warning", id="reset")
        yield TimeDisplay("00:00:00.00")


class StopWatch(App):
    BINDINGS = [
        ("d", "toggle_dark_mode", "Toggle Dark Mode"),
    ]

    CSS_PATH = "stopwatch.css"

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with ScrollableContainer(id="Stopwatches"):
            yield StopwatchWidget()
            yield StopwatchWidget()
            yield StopwatchWidget()
        yield Footer()

    def action_toggle_dark_mode(self) -> None:
        if self.theme == "textual-dark":
            self.theme = "textual-light"
        else:
            self.theme = "textual-dark"


if __name__ == "__main__":
    StopWatch().run()