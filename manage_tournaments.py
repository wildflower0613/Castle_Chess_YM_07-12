from commands import TournamentListCmd
from screens import (
    TournamentList,
    TournamentView,
    TournamentCreate,
    TournamentRegisterPlayer,
    TournamentRoundResults,
    TournamentReport,
)


class App:
    """The main controller for the tournament management program."""

    SCREENS = {
        "tournament-list": TournamentList,
        "tournament-view": TournamentView,
        "tournament-create": TournamentCreate,
        "tournament-register": TournamentRegisterPlayer,
        "tournament-round": TournamentRoundResults,
        "tournament-report": TournamentReport,
        "exit": False,
    }

    def __init__(self):
        command = TournamentListCmd()
        self.context = command()

    def run(self):
        while self.context.run:
            screen = self.SCREENS[self.context.screen]
            try:
                command = screen(**self.context.kwargs).run()
                self.context = command()
            except KeyboardInterrupt:
                print("\nBye!")
                self.context.run = False


if __name__ == "__main__":
    app = App()
    app.run()
