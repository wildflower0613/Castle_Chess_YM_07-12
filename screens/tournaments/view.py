from commands import NoopCmd, TournamentListCmd, TournamentStartCmd, TournamentAdvanceRoundCmd

from ..base_screen import BaseScreen


class TournamentView(BaseScreen):
    """Manage a single tournament: view status, register players, enter results, advance rounds."""

    def __init__(self, tournament, manager):
        self.tournament = tournament
        self.manager = manager

    def display(self):
        t = self.tournament
        print(f"## {t.name}")
        print(f"Venue : {t.venue}")
        print(f"Dates : {t.start_date} → {t.end_date}")
        print(f"Rounds: {t.number_of_rounds}  |  Players: {len(t.players)}")

        if t.completed:
            print("Status: COMPLETED")
        elif t.current_round == 0:
            print("Status: Not started yet")
        else:
            current = t.rounds[t.current_round - 1]
            done = sum(1 for m in current.matches if m.completed)
            total = len(current.matches)
            print(f"Status: Round {t.current_round}/{t.number_of_rounds} ({done}/{total} matches done)")

        if t.players:
            print("\nStandings:")
            for rank, player in enumerate(t.get_standings(), 1):
                pts = t.get_points(player)
                print(f"  {rank:>2}. {player.name:<25} {pts:.1f} pts")

    def get_command(self):
        t = self.tournament
        options = []

        # Build the list of valid actions based on tournament state.
        if not t.completed and t.current_round == 0:
            options.append(("R", "Register a player"))
            if len(t.players) >= 2:
                options.append(("S", "Start tournament (generate round 1)"))

        if not t.completed and t.current_round > 0:
            current = t.rounds[t.current_round - 1]
            if not current.is_finished():
                options.append(("E", "Enter match results for current round"))
            else:
                options.append(("A", "Advance to next round"))

        options.append(("P", "View full report"))
        options.append(("B", "Back to tournament list"))

        valid_keys = {k for k, _ in options}

        while True:
            print("")
            for key, label in options:
                print(f"  [{key}] {label}")
            value = self.input_string()
            action = value.upper()
            if action not in valid_keys:
                continue
            if action == "R":
                return NoopCmd("tournament-register", tournament=t, manager=self.manager)
            elif action == "S":
                return TournamentStartCmd(t, self.manager)
            elif action == "E":
                return NoopCmd("tournament-round", tournament=t, manager=self.manager)
            elif action == "A":
                return TournamentAdvanceRoundCmd(t, self.manager)
            elif action == "P":
                return NoopCmd("tournament-report", tournament=t, manager=self.manager)
            elif action == "B":
                return TournamentListCmd()
