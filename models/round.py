from .match import Match


class Round:
    """A single round in a tournament, containing one match per pair of players."""

    def __init__(self, number):
        self.number = number
        self.matches = []
        self.completed = False

    def add_match(self, match):
        """Add a Match to this round."""
        self.matches.append(match)

    def is_finished(self):
        """Return True if every match in this round has been completed."""
        return all(match.completed for match in self.matches)

    def __str__(self):
        return f"Round {self.number}"

    def to_dict(self):
        """Serialize to a list of match dicts (matches the existing JSON format)."""
        return [match.to_dict() for match in self.matches]

    @classmethod
    def from_dict(cls, number, data, player_lookup):
        """
        Recreate a Round from its number, a list of match dicts, and a player lookup.
        player_lookup is a {chess_id: Player} dict.
        """
        round_ = cls(number)
        for match_data in data:
            match = Match.from_dict(match_data, player_lookup)
            if match is not None:
                round_.add_match(match)
        # Mark the round complete if all its matches are already done
        round_.completed = round_.is_finished()
        return round_
