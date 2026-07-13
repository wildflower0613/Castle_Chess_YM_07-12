from commands import ExitCmd, NoopCmd

from ..base_screen import BaseScreen


class TournamentList(BaseScreen):
    """Main tournament screen: shows all tournaments and lets the user navigate."""

    def __init__(self, tournaments, manager):
        self.tournaments = tournaments
        self.manager = manager

    def display(self):
        print("## Tournaments")
        if not self.tournaments:
            print("  (no tournaments yet — press C to create one)")
        for i, t in enumerate(self.tournaments, 1):
            if t.completed:
                status = "Completed"
            elif t.current_round == 0:
                status = f"Not started ({len(t.players)} players)"
            else:
                status = f"Round {t.current_round}/{t.number_of_rounds}"
            print(f"  {i}. {t.name} — {status}")

    def get_command(self):
        while True:
            print("Enter a number to view a tournament, C to create one, B to go back, X to exit.")
            value = self.input_string()
            if value.isdigit():
                idx = int(value) - 1
                if 0 <= idx < len(self.tournaments):
                    t = self.tournaments[idx]
                    return NoopCmd("tournament-view", tournament=t, manager=self.manager)
            elif value.upper() == "C":
                return NoopCmd("tournament-create", manager=self.manager)
            elif value.upper() == "B":
                return NoopCmd("main-menu")
            elif value.upper() == "X":
                return ExitCmd()
