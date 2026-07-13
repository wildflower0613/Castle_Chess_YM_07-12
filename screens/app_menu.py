from commands import ClubListCmd, ExitCmd, TournamentListCmd

from .base_screen import BaseScreen


class AppMenu(BaseScreen):
    """Combined top-level menu: route to clubs, tournaments, or exit."""

    display = "=== Castle Chess ==="

    def __init__(self, **kwargs):
        pass

    def get_command(self):
        while True:
            print("  [C] Manage clubs")
            print("  [T] Manage tournaments")
            print("  [X] Exit")
            value = self.input_string()
            if value.upper() == "C":
                return ClubListCmd("club-list")
            elif value.upper() == "T":
                return TournamentListCmd()
            elif value.upper() == "X":
                return ExitCmd()
