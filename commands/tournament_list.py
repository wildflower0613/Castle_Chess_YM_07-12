from commands.context import Context
from models import TournamentManager

from .base import BaseCommand


class TournamentListCmd(BaseCommand):
    """Load all tournaments from disk and show the tournament list screen."""

    def execute(self):
        manager = TournamentManager()
        return Context("tournament-list", tournaments=manager.tournaments, manager=manager)