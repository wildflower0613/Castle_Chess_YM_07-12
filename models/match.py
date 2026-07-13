class Match:
    """A chess match between two players."""

    def __init__(self, players, completed=False, winner=None, tie=False):
        self.players = players  # list of two Player instances
        self.completed = completed
        self.winner = winner    # a Player instance, or None
        self.tie = tie

    def set_winner(self, player):
        """Record the winning player and mark the match as finished."""
        if player not in self.players:
            raise ValueError(f"{player} is not in this match.")
        self.winner = player
        self.completed = True

    def set_tie(self):
        """Record this match as a draw (each player earns 0.5 points)."""
        self.tie = True
        self.completed = True

    def __str__(self):
        return f"{self.players[0]} vs {self.players[1]}"

    def to_dict(self):
        """Serialize to a JSON-compatible dictionary."""
        return {
            "players": [p.chess_id for p in self.players],
            "completed": self.completed,
            "winner": self.winner.chess_id if self.winner else None,
            "tie": self.tie,
        }

    @classmethod
    def from_dict(cls, data, player_lookup):
        """
        Recreate a Match from a dictionary.
        player_lookup is a {chess_id: Player} dict used to resolve player references.
        Returns None if either player cannot be resolved.
        """
        players = [player_lookup[cid] for cid in data["players"] if cid in player_lookup]
        if len(players) != 2:
            return None
        winner_id = data.get("winner")
        winner = player_lookup.get(winner_id) if winner_id else None

        # Support the older JSON format where a tie is represented as
        # completed=true with winner=null (no explicit "tie" field).
        tie = data.get("tie", False)
        if data.get("completed") and not winner_id:
            tie = True

        return cls(
            players=players,
            completed=data.get("completed", False),
            winner=winner,
            tie=tie,
        )