from commands.context import Context

from .base import BaseCommand


class TournamentStartCmd(BaseCommand):
    """Generate round 1 for a tournament and save."""

    def __init__(self, tournament, manager):
        self.tournament = tournament
        self.manager = manager

    def execute(self):
        self.tournament.generate_first_round()
        self.manager.save(self.tournament)
        return Context("tournament-view", tournament=self.tournament, manager=self.manager)