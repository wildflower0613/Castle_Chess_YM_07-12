from commands.context import Context
from models import ClubManager

from .base import BaseCommand


class ClubListCmd(BaseCommand):
    """Command to get the list of clubs"""

    def __init__(self, screen="main-menu"):
        self.screen = screen

    def execute(self):
        cm = ClubManager()
        return Context(self.screen, clubs=cm.clubs)

