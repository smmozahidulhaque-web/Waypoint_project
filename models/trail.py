from models.distance import Distance


class Trail:
    """
    Represents a hiking trail.
    """

    # Allowed difficulty levels
    VALID_DIFFICULTIES = {"Easy", "Moderate", "Hard"}

    # Default distance unit for newly created trails
    default_unit = "km"

    def __init__(self, trail_id, name, distance, elevation_gain_m, difficulty):
        """
        Initialize a Trail object.
        """

        if not isinstance(distance, Distance):
            raise TypeError("distance must be a Distance object.")

        if elevation_gain_m < 0:
            raise ValueError("Elevation gain cannot be negative.")

        if not self.validate_name(name):
            raise ValueError("Trail name cannot be empty.")

        self.id = trail_id
        self.name = name
        self.distance = distance
        self.elevation_gain_m = elevation_gain_m

        # Private attribute
        self.__difficulty = None
        self.set_difficulty(difficulty)

    @property
    def difficulty(self):
        """
        Read-only access to difficulty.
        """
        return self.__difficulty

    def set_difficulty(self, difficulty):
        """
        Validate and update the trail difficulty.
        """
        if difficulty not in Trail.VALID_DIFFICULTIES:
            raise ValueError(
                f"Difficulty must be one of {Trail.VALID_DIFFICULTIES}"
            )

        self.__difficulty = difficulty

    @classmethod
    def set_default_unit(cls, unit):
        """
        Change the default distance unit for future trails.
        """
        if unit not in Distance.VALID_UNITS:
            raise ValueError("Unit must be 'km' or 'mi'.")

        cls.default_unit = unit

    @classmethod
    def from_dict(cls, data):
        """
        Create a Trail from an API-style dictionary.

        Expected dictionary:
        {
            "id": 1,
            "name": "Pine Ridge",
            "distance": 12.5,
            "elevation_gain_m": 450,
            "difficulty": "Moderate"
        }
        """

        distance = Distance(
            data["distance"],
            cls.default_unit
        )

        return cls(
            trail_id=data["id"],
            name=data["name"],
            distance=distance,
            elevation_gain_m=data["elevation_gain_m"],
            difficulty=data["difficulty"]
        )

    @staticmethod
    def validate_name(name):
        """
        Returns True if the trail name is valid.
        """
        return isinstance(name, str) and len(name.strip()) > 0

    @staticmethod
    def validate_elevation(value):
        """
        Returns True if elevation is valid.
        """
        return value >= 0

    def __eq__(self, other):
        """
        Two trails are equal if their IDs are equal.
        """
        if not isinstance(other, Trail):
            return NotImplemented

        return self.id == other.id

    def __str__(self):
        return (
            f"Trail(ID={self.id}, "
            f"Name='{self.name}', "
            f"Distance={self.distance}, "
            f"Elevation={self.elevation_gain_m} m, "
            f"Difficulty={self.difficulty})"
        )

    def __repr__(self):
        return (
            f"Trail({self.id}, "
            f"'{self.name}', "
            f"{repr(self.distance)}, "
            f"{self.elevation_gain_m}, "
            f"'{self.difficulty}')"
        )