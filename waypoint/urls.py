from django.contrib import admin
from django.urls import path

from . import views
from trails import views as trails_views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "report/",
        views.report,
        name="report"
    ),

    path(
        "search/",
        views.search,
        name="search"
    ),

    path(
        "catalog/",
        views.catalog,
        name="catalog"
    ),

    path(
        "trails/",
        trails_views.catalog,
        name="trails"
    ),

    path(
        "admin/",
        admin.site.urls
    ),

]