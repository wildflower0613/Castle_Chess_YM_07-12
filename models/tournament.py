import random

from .match import Match
from .round import Round


class Tournament:
    """
    Manages a chess tournament: players, rounds, matchmaking, and scoring.

    Rounds are generated one at a time. The first round uses random pairings.
    Later rounds pair players by descending points, avoiding rematches where possible.
    """

    def __init__(self, name, venue, start_date, end_date, number_of_rounds=4):
        self.name = name
        self.venue = venue
        self.start_date = start_date        # string in DD-MM-YYYY format
        self.end_date = end_date
        self.number_of_rounds = number_of_rounds
        self.current_round = 0              # 0 means the tournament has not started yet
        self.rounds = []
        self.players = []
        self.completed = False

    def register_player(self, player):
        """Add a player to the tournament roster."""
        self.players.append(player)

    # --- Scoring ---

    def get_points(self, player):
        """Calculate total tournament points earned by a player so far."""
        points = 0.0
        for round_ in self.rounds:
            for match in round_.matches:
                if not match.completed:
                    continue
                if match.tie and player in match.players:
                    points += 0.5
                elif match.winner is not None and match.winner == player:
                    points += 1.0
        return points

    def get_standings(self):
        """Return all players sorted by points descending (highest score first)."""
        return sorted(self.players, key=self.get_points, reverse=True)

    # --- Matchmaking helpers ---

    def _get_played_pairs(self):
        """Return a set of frozensets for every pair that has already met."""
        pairs = set()
        for round_ in self.rounds:
            for match in round_.matches:
                pairs.add(frozenset(match.players))
        return pairs

    # --- Round generation ---

    def generate_first_round(self):
        """Create round 1 with random pairings and return it."""
        if self.rounds:
            raise RuntimeError("Round 1 has already been generated.")

        shuffled = self.players.copy()
        random.shuffle(shuffled)

        round_ = Round(1)
        for i in range(0, len(shuffled) - 1, 2):
            round_.add_match(Match([shuffled[i], shuffled[i + 1]]))

        self.rounds.append(round_)
        self.current_round = 1
        return round_

    def generate_next_round(self):
        """
        Create the next round, pairing players by descending points.
        Rematches are avoided whenever at least one fresh opponent is available.
        Returns the new Round.
        """
        sorted_players = self.get_standings()
        played_pairs = self._get_played_pairs()

        unmatched = sorted_players.copy()
        matches = []
        while len(unmatched) >= 2:
            player = unmatched.pop(0)
            paired = False
            # Try to find the highest-ranked opponent this player hasn't faced yet
            for i, opponent in enumerate(unmatched):
                if frozenset([player, opponent]) not in played_pairs:
                    matches.append(Match([player, opponent]))
                    unmatched.pop(i)
                    paired = True
                    break
            if not paired:
                # Everyone left has already played this player; accept the rematch
                matches.append(Match([player, unmatched.pop(0)]))

        round_number = len(self.rounds) + 1
        round_ = Round(round_number)
        for match in matches:
            round_.add_match(match)

        self.rounds.append(round_)
        self.current_round = round_number
        return round_

    # --- Advancing the tournament ---

    def advance_round(self):
        """
        Mark the current round complete and generate the next one.
        If this was the final round, mark the tournament as completed instead.
        Returns the new Round, or None if the tournament is now finished.
        """
        current = self.rounds[self.current_round - 1]
        if not current.is_finished():
            raise RuntimeError("Cannot advance: not all matches in this round are completed.")
        current.completed = True

        if self.current_round >= self.number_of_rounds:
            self.completed = True
            return None

        return self.generate_next_round()

    # --- Serialization ---

    def to_dict(self):
        """Serialize to a JSON-compatible dictionary (mirrors the existing file format)."""
        return {
            "name": self.name,
            "venue": self.venue,
            "dates": {
                "from": self.start_date,
                "to": self.end_date,
            },
            "number_of_rounds": self.number_of_rounds,
            "current_round": self.current_round if not self.completed else None,
            "completed": self.completed,
            "players": [p.chess_id for p in self.players],
            "rounds": [round_.to_dict() for round_ in self.rounds],
        }

    @classmethod
    def from_dict(cls, data, player_lookup):
        """
        Recreate a Tournament from a dictionary.
        player_lookup is a {chess_id: Player} dict built from the relevant clubs.
        """
        tournament = cls(
            name=data["name"],
            venue=data["venue"],
            start_date=data["dates"]["from"],
            end_date=data["dates"]["to"],
            number_of_rounds=data["number_of_rounds"],
        )
        tournament.completed = data.get("completed", False)
        tournament.current_round = data.get("current_round") or 0

        for chess_id in data.get("players", []):
            if chess_id in player_lookup:
                tournament.players.append(player_lookup[chess_id])

        for i, round_data in enumerate(data.get("rounds", []), start=1):
            tournament.rounds.append(Round.from_dict(i, round_data, player_lookup))

        return tournament
