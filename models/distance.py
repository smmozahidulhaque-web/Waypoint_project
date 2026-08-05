class Distance:
    """
    Represents a distance in either kilometers or miles.
    """

    VALID_UNITS = ("km", "mi")
    KM_TO_MI = 0.621371

    def __init__(self, magnitude: float, unit: str):
        if magnitude < 0:
            raise ValueError("Distance cannot be negative.")

        if unit not in self.VALID_UNITS:
            raise ValueError("Unit must be 'km' or 'mi'.")

        self._magnitude = float(magnitude)
        self._unit = unit

    @property
    def magnitude(self):
        return self._magnitude

    @property
    def unit(self):
        return self._unit

    def convert(self):
        """
        Return a new Distance object converted to the other unit.
        """
        if self.unit == "km":
            return Distance(self.magnitude * self.KM_TO_MI, "mi")
        else:
            return Distance(self.magnitude / self.KM_TO_MI, "km")

    def __str__(self):
        return f"{self.magnitude:.2f} {self.unit}"

    def __repr__(self):
        return f"Distance({self.magnitude}, '{self.unit}')"