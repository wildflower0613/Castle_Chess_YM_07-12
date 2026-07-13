from commands.context import Context

from .base import BaseCommand


class TournamentAdvanceRoundCmd(BaseCommand):
    """Mark the current round done, generate the next one (or complete the tournament)."""

    def __init__(self, tournament, manager):
        self.tournament = tournament
        self.manager = manager

    def execute(self):
        self.tournament.advance_round()
        self.manager.save(self.tournament)
        return Context("tournament-view", tournament=self.tournament, manager=self.manager)
