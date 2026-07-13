from commands import TournamentCreateCmd

from ..base_screen import BaseScreen


class TournamentCreate(BaseScreen):
    """Collect information for a new tournament."""

    display = "## Create Tournament"

    def __init__(self, manager):
        self.manager = manager

    def _input_rounds(self):
        """Ask for a positive integer number of rounds (defaults to 4)."""
        while True:
            value = self.input_string(prompt="Number of rounds", default="4")
            if value.isdigit() and int(value) > 0:
                return int(value)
            print("Please enter a positive whole number.")

    def get_command(self):
        name = self.input_string(prompt="Tournament name", empty=True)
        venue = self.input_string(prompt="Venue", empty=True)
        start_date = self.input_date(prompt="Start date (dd-mm-yyyy)", empty=True)
        end_date = self.input_date(prompt="End date (dd-mm-yyyy)", empty=True)
        number_of_rounds = self._input_rounds()

        return TournamentCreateCmd(
            self.manager, name, venue, start_date, end_date, number_of_rounds
        )

