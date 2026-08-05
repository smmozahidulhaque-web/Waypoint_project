from django.shortcuts import render


def home(request):
    return render(request, "home.html", {
        "greeting": "Welcome to Waypoint!"
    })


def report(request):

    if request.method == "POST":

        name = request.POST.get("name")

        email = request.POST.get("email")

        trail = request.POST.get("trail")

        note = request.POST.get("note")

        return render(

            request,

            "thank_you.html",

            {

                "name": name,

                "email": email,

                "trail": trail,

                "note": note

            }

        )

    return render(

        request,

        "report.html"

    )


def search(request):

    query = request.GET.get(

        "q",

        ""

    )

    return render(

        request,

        "search.html",

        {

            "query": query

        }

    )


def catalog(request):

    trails = [

        {
            "name": "Pine Ridge",
            "distance": 10.2,
            "elevation": 250,
            "difficulty": "Moderate",
            "is_open": True
        },

        {
            "name": "Forest Run",
            "distance": 6.5,
            "elevation": 120,
            "difficulty": "Easy",
            "is_open": True
        },

        {
            "name": "Mountain Pass",
            "distance": 25.8,
            "elevation": 850,
            "difficulty": "Expert",
            "is_open": False
        },

        {
            "name": "Lake Loop",
            "distance": 8.4,
            "elevation": 80,
            "difficulty": "Easy",
            "is_open": True
        },

        {
            "name": "Rock Trail",
            "distance": 15.7,
            "elevation": 500,
            "difficulty": "Expert",
            "is_open": True
        },

        {
            "name": "River Walk",
            "distance": 4.8,
            "elevation": 40,
            "difficulty": "Easy",
            "is_open": False
        }

    ]

    return render(
        request,
        "catalog.html",
        {
            "trails": trails
        }
    )