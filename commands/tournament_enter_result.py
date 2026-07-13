from commands.context import Context

from .base import BaseCommand


class TournamentEnterResultCmd(BaseCommand):
    """Record the result of one match (win or draw) and save the tournament."""

    def __init__(self, tournament, manager, match, winner):
        self.tournament = tournament
        self.manager = manager
        self.match = match
        self.winner = winner  # a Player instance, or None for a draw

    def execute(self):
        if self.winner is None:
            self.match.set_tie()
        else:
            self.match.set_winner(self.winner)
        self.manager.save(self.tournament)
        return Context("tournament-round", tournament=self.tournament, manager=self.manager)