class Distance:

    VALID_UNITS = ("km", "mi")
    KM_TO_MI = 0.621371

    def __init__(self, magnitude, unit):

        if magnitude < 0:
            raise ValueError("Distance cannot be negative")

        if unit not in self.VALID_UNITS:
            raise ValueError("Invalid unit")

        self._magnitude = float(magnitude)
        self._unit = unit


    @property
    def magnitude(self):
        return self._magnitude


    @property
    def unit(self):
        return self._unit


    def convert(self, unit):

        if unit == self.unit:
            return Distance(self.magnitude, self.unit)

        if unit == "km":
            return Distance(
                self.magnitude / self.KM_TO_MI,
                "km"
            )

        return Distance(
            self.magnitude * self.KM_TO_MI,
            "mi"
        )


    def _km_value(self):
        if self.unit == "km":
            return self.magnitude

        return self.magnitude / self.KM_TO_MI


    def __add__(self, other):

        total = self._km_value() + other._km_value()

        return Distance(total, "km")


    def __sub__(self, other):

        result = self._km_value() - other._km_value()

        if result < 0:
            raise ValueError("Distance cannot be negative")

        return Distance(result, "km")


    def __eq__(self, other):

        return self._km_value() == other._km_value()


    def __lt__(self, other):

        return self._km_value() < other._km_value()


    def __gt__(self, other):

        return self._km_value() > other._km_value()


    def __str__(self):

        return f"{self.magnitude:.2f} {self.unit}"


    def __repr__(self):

        return f"Distance({self.magnitude}, '{self.unit}')"