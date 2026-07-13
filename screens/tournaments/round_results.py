from commands import NoopCmd, TournamentEnterResultCmd

from ..base_screen import BaseScreen


class TournamentRoundResults(BaseScreen):
    """
    Show the matches for the current round and let the user record a result
    for one match at a time.  After each save the screen is re-displayed,
    so the user can work through the matches at their own pace.
    """

    def __init__(self, tournament, manager):
        self.tournament = tournament
        self.manager = manager
        self.current_round = tournament.rounds[tournament.current_round - 1]

    def display(self):
        t = self.tournament
        print(f"## {t.name} — Round {t.current_round}")
        for i, match in enumerate(self.current_round.matches, 1):
            p1, p2 = match.players
            if match.tie:
                result = "Draw"
            elif match.winner:
                result = f"{match.winner.name} wins"
            elif match.completed:
                result = "Done"
            else:
                result = "Pending"
            print(f"  {i}. {p1.name} vs {p2.name}  [{result}]")

    def get_command(self):
        # Only offer matches that still need a result.
        pending = [
            (i, m)
            for i, m in enumerate(self.current_round.matches, 1)
            if not m.completed
        ]

        if not pending:
            print("\nAll matches in this round are done.")
            print("Press any key to return to the tournament view.")
            self.input_string()
            return NoopCmd(
                "tournament-view",
                tournament=self.tournament,
                manager=self.manager,
            )

        while True:
            print("Enter the match number to record its result, B to go back.")
            value = self.input_string()
            if value.upper() == "B":
                return NoopCmd(
                    "tournament-view",
                    tournament=self.tournament,
                    manager=self.manager,
                )
            if value.isdigit():
                match_num = int(value)
                # Check whether this match number is still pending.
                match_obj = None
                for num, m in pending:
                    if num == match_num:
                        match_obj = m
                        break
                if match_obj is None:
                    print("That match number is not available or already done.")
                    continue

                p1, p2 = match_obj.players
                print(f"\n  1. {p1.name} wins")
                print(f"  2. {p2.name} wins")
                print("  D. Draw")
                while True:
                    choice = self.input_string(prompt="Result")
                    if choice == "1":
                        winner = p1
                        break
                    elif choice == "2":
                        winner = p2
                        break
                    elif choice.upper() == "D":
                        winner = None
                        break
                    print("Please enter 1, 2, or D.")

                return TournamentEnterResultCmd(
                    self.tournament, self.manager, match_obj, winner
                )
