from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.catalog,
        name="catalog"
    ),

        path(
        "trails/",
        include("trails.urls")
    ),

    path(
        "admin/",
        admin.site.urls
    ),

        path(
        "park/<int:park_id>/",
        views.park_trails,
        name="park_trails"
    ),


]