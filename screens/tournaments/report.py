from commands import NoopCmd

from ..base_screen import BaseScreen


class TournamentReport(BaseScreen):
    """Display a full tournament report: standings and all round results."""

    def __init__(self, tournament, manager):
        self.tournament = tournament
        self.manager = manager

    def display(self):
        t = self.tournament
        print(f"## Tournament Report: {t.name}")
        print(f"Venue : {t.venue}")
        print(f"Dates : {t.start_date} → {t.end_date}")
        print(f"Rounds: {t.number_of_rounds}  |  Players: {len(t.players)}")
        status = "Completed" if t.completed else f"Round {t.current_round}/{t.number_of_rounds}"
        print(f"Status: {status}")

        print("\n### Standings")
        standings = t.get_standings()
        for rank, player in enumerate(standings, 1):
            pts = t.get_points(player)
            print(f"  {rank:>2}. {player.name:<25} {pts:.1f} pts")

        if t.rounds:
            print("\n### Round Results")
            for round_ in t.rounds:
                print(f"\nRound {round_.number}:")
                for match in round_.matches:
                    p1, p2 = match.players
                    if match.tie:
                        result_str = "Draw"
                    elif match.winner:
                        result_str = f"{match.winner.name} wins"
                    else:
                        result_str = "Not played yet"
                    print(f"  {p1.name} vs {p2.name}  —  {result_str}")

    def get_command(self):
        while True:
            print("\nPress B to go back.")
            value = self.input_string()
            if value.upper() == "B":
                return NoopCmd(
                    "tournament-view",
                    tournament=self.tournament,
                    manager=self.manager,
                )
