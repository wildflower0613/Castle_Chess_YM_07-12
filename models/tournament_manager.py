import json
from pathlib import Path

from .club_manager import ClubManager
from .tournament import Tournament


class TournamentManager:
    """
    Loads, saves, and creates Tournament objects from the data/tournaments folder.

    Each JSON file in that folder holds one tournament. Player references in
    those files are chess IDs; we resolve them to Player objects by loading
    every club the ClubManager knows about.
    """

    def __init__(self, data_folder="data/tournaments", club_manager=None):
        self.data_folder = Path(data_folder)
        self.tournaments = []
        # Maps each tournament's object id to its file path so we can save it back.
        self._filepaths = {}

        # Build a {chess_id: Player} lookup from every known club.
        if club_manager is None:
            club_manager = ClubManager()
        self.player_lookup = {
            p.chess_id: p
            for club in club_manager.clubs
            for p in club.players
        }

        # Load every .json file in the tournaments folder.
        for filepath in sorted(self.data_folder.iterdir()):
            if not (filepath.is_file() and filepath.suffix == ".json"):
                continue
            try:
                with open(filepath) as f:
                    data = json.load(f)
                tournament = Tournament.from_dict(data, self.player_lookup)
                self.tournaments.append(tournament)
                self._filepaths[id(tournament)] = filepath
            except (json.JSONDecodeError, KeyError) as exc:
                print(f"Warning: could not load {filepath.name}: {exc}")

    def save(self, tournament):
        """Write a tournament back to its JSON file."""
        filepath = self._filepaths[id(tournament)]
        with open(filepath, "w") as f:
            json.dump(tournament.to_dict(), f, indent=4)

    def create(self, name, venue, start_date, end_date, number_of_rounds=4):
        """Create a new Tournament, persist it to a new file, and return it."""
        tournament = Tournament(name, venue, start_date, end_date, number_of_rounds)
        safe_name = name.replace(" ", "_").lower()
        filepath = self.data_folder / f"{safe_name}.json"
        self.tournaments.append(tournament)
        self._filepaths[id(tournament)] = filepath
        self.save(tournament)
        return tournament
