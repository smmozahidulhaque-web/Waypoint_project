from waypoint_core.distance import Distance
from waypoint_core.day_hike import DayHike
from waypoint_core.backpacking import BackpackingRoute
from waypoint_core.trail_run import TrailRun
from waypoint_core.guided_hike import GuidedDayHike



trails = [

DayHike(
1,
"Pine Ridge",
Distance(10,"km"),
250,
"Moderate"
),


BackpackingRoute(
2,
"Mountain Pass",
Distance(30,"km"),
800,
"Hard"
),


TrailRun(
3,
"Forest Run",
Distance(8,"km"),
100,
"Easy"
),


GuidedDayHike(
4,
"Lake Trail",
Distance(5,"km"),
50,
"Easy",
"John"
)

]



class FakeTrail:


    def estimated_time(self):

        return "Fake time"



    def summary(self):

        return "Fake trail"



trails.append(FakeTrail())



for trail in trails:

    print(
        type(trail).__name__,
        ":",
        trail.estimated_time()
    )



print("\nMRO:")
print(GuidedDayHike.__mro__)



print("\nDistance test:")

d1 = Distance(3,"km")
d2 = Distance(2,"km")

print(d1+d2)