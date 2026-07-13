from commands import NoopCmd, TournamentRegisterPlayerCmd

from ..base_screen import BaseScreen


class TournamentRegisterPlayer(BaseScreen):
    """Show players available to register and let the user pick one."""

    def __init__(self, tournament, manager):
        self.tournament = tournament
        self.manager = manager
        # Filter out players already registered so the list only shows available ones.
        registered_ids = {p.chess_id for p in tournament.players}
        self.available = [
            p for p in manager.player_lookup.values()
            if p.chess_id not in registered_ids
        ]

    def display(self):
        print(f"## Register Player — {self.tournament.name}")
        if not self.available:
            print("  (all known players are already registered)")
        for i, p in enumerate(self.available, 1):
            print(f"  {i}. {p.name} ({p.chess_id})")

    def get_command(self):
        while True:
            print("Enter a number to register that player, B to go back.")
            value = self.input_string()
            if value.upper() == "B":
                return NoopCmd(
                    "tournament-view",
                    tournament=self.tournament,
                    manager=self.manager,
                )
            if value.isdigit():
                idx = int(value) - 1
                if 0 <= idx < len(self.available):
                    return TournamentRegisterPlayerCmd(
                        self.tournament, self.available[idx], self.manager
                    )
