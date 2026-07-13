from commands.context import Context

from .base import BaseCommand


class TournamentCreateCmd(BaseCommand):
    """Create a new tournament through the manager and navigate to its view screen."""

    def __init__(self, manager, name, venue, start_date, end_date, number_of_rounds):
        self.manager = manager
        self.name = name
        self.venue = venue
        self.start_date = start_date
        self.end_date = end_date
        self.number_of_rounds = number_of_rounds

    def execute(self):
        tournament = self.manager.create(
            self.name, self.venue, self.start_date, self.end_date, self.number_of_rounds
        )
        return Context("tournament-view", tournament=tournament, manager=self.manager)