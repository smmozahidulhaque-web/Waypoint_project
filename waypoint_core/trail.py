from abc import ABC, abstractmethod
from waypoint_core.distance import Distance


class Trail(ABC):

    VALID_DIFFICULTIES = {
        "Easy",
        "Moderate",
        "Hard"
    }


    def __init__(
        self,
        trail_id,
        name,
        distance,
        elevation_gain_m,
        difficulty
    ):

        self.id = trail_id
        self.name = name
        self.distance = distance
        self.elevation_gain_m = elevation_gain_m

        self.set_difficulty(difficulty)



    def set_difficulty(self, difficulty):

        if difficulty not in self.VALID_DIFFICULTIES:
            raise ValueError(
                "Invalid difficulty"
            )

        self.difficulty = difficulty



    @abstractmethod
    def estimated_time(self):
        pass



    @abstractmethod
    def summary(self):
        pass



    def __eq__(self, other):

        return self.id == other.id