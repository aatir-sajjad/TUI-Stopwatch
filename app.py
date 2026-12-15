from time import monotonic

from textual import on
from textual.app import App, ComposeResult
from textual.containers import ScrollableContainer
from textual.reactive import reactive
from textual.widgets import Button, Footer, Header, Static


class TimeDisplay(Static):
    time_elapsed = reactive(0.0)

    def watch_time_elapsed(self, time_elapsed: float) -> None:
        minutes, seconds = divmod(time_elapsed, 60)
        hours, minutes = divmod(minutes, 60)
        self.update(f"{hours:02,.0f}:{minutes:02.0f}:{seconds:05.2f}")


class StopwatchWidget(Static):
    start_time = 0.0
    elapsed_before_start = 0.0

    def on_mount(self) -> None:
        self.timer = self.set_interval(1 / 60, self.update_time, pause=True)

    def update_time(self) -> None:
        self.query_one(TimeDisplay).time_elapsed = (
            self.elapsed_before_start + (monotonic() - self.start_time)
        )

    @on(Button.Pressed, "#start")
    def start_stopwatch(self) -> None:
        self.start_time = monotonic()
        self.elapsed_before_start = self.query_one(TimeDisplay).time_elapsed
        self.timer.resume()
        self.add_class("Started")

    @on(Button.Pressed, "#stop")
    def stop_stopwatch(self) -> None:
        self.timer.pause()
        self.update_time()
        self.elapsed_before_start = self.query_one(TimeDisplay).time_elapsed
        self.remove_class("Started")

    @on(Button.Pressed, "#reset")
    def reset_stopwatch(self) -> None:
        self.timer.pause()
        self.start_time = monotonic()
        self.elapsed_before_start = 0.0
        self.query_one(TimeDisplay).time_elapsed = 0.0
        self.remove_class("Started")

    def compose(self) -> ComposeResult:
        yield Button("Start", variant="success", id="start")
        yield Button("Stop", variant="error", id="stop")
        yield Button("Reset", variant="warning", id="reset")
        yield TimeDisplay("00:00:00.00")


class StopWatch(App):
    BINDINGS = [
        ("d", "toggle_dark_mode", "Toggle Dark Mode"),
        ("q", "quit", "Quit"),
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