from commands.context import Context
from models import TournamentManager
from screens import (
    AppMenu,
    ClubCreate,
    ClubView,
    MainMenu,
    PlayerEdit,
    PlayerView,
    TournamentCreate,
    TournamentList,
    TournamentRegisterPlayer,
    TournamentReport,
    TournamentRoundResults,
    TournamentView,
)


class App:
    """Single entry point combining club and tournament management."""

    SCREENS = {
        # Combined top-level chooser
        "main-menu": AppMenu,
        # Club flow ("club-list" key so it coexists cleanly with "main-menu" = AppMenu)
        "club-list": MainMenu,
        "club-create": ClubCreate,
        "club-view": ClubView,
        "player-view": PlayerView,
        "player-edit": PlayerEdit,
        "player-create": PlayerEdit,
        # Tournament flow
        "tournament-list": TournamentList,
        "tournament-view": TournamentView,
        "tournament-create": TournamentCreate,
        "tournament-register": TournamentRegisterPlayer,
        "tournament-round": TournamentRoundResults,
        "tournament-report": TournamentReport,
        "exit": False,
    }

    def __init__(self):
        manager = TournamentManager()
        in_progress = next(
            (t for t in manager.tournaments if not t.completed and t.current_round > 0),
            None,
        )
        if in_progress:
            self.context = Context("tournament-view", tournament=in_progress, manager=manager)
        else:
            self.context = Context("main-menu")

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
