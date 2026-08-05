from django.contrib import admin
from .models import Park, Trail


@admin.register(Park)
class ParkAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "region",
    )

    search_fields = (
        "name",
        "region",
    )


@admin.register(Trail)
class TrailAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "park",
        "distance_km",
        "difficulty",
        "is_open",
    )

    search_fields = (
        "name",
        "difficulty",
    )

    list_filter = (
        "park",
        "difficulty",
        "is_open",
    )