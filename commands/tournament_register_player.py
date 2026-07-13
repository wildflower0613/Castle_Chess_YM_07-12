from commands.context import Context

from .base import BaseCommand


class TournamentRegisterPlayerCmd(BaseCommand):
    """Add a player to a tournament and save."""

    def __init__(self, tournament, player, manager):
        self.tournament = tournament
        self.player = player
        self.manager = manager

    def execute(self):
        self.tournament.register_player(self.player)
        self.manager.save(self.tournament)
        return Context("tournament-view", tournament=self.tournament, manager=self.manager)
