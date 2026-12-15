from textual.app import App
from textual.containers import ScrollableContainer
from textual.widgets import Header, Footer, Button, Static


class TimeDisplay(Static):
    pass

class StopwatchWidget(Static):

    def compose(self):
        yield Button("Start", variant="success")
        yield Button("Stop", variant="error")
        yield Button("Resume", variant="warning")
        yield TimeDisplay("00:00:00.00")


class StopWatch(App):

    BINDINGS = [
        ("d", "toggle_dark_mode()", "Toggle Dark Mode")
    ]

    def compose(self):

        yield Header(show_clock=True)
        yield Footer()
        with ScrollableContainer(id="Stopwatches"):
            yield StopwatchWidget()
            yield StopwatchWidget()
            yield StopwatchWidget()

    def action_toggle_dark_mode(self):
        if self.theme == "textual-dark":
            self.theme = "textual-light"
        else:
            self.theme = "textual-dark"

if __name__ == "__main__":
    StopWatch().run()
