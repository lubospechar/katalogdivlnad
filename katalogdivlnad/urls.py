from django.contrib import admin
from django.urls import path, include
from django.views.i18n import set_language

from catalog.views import (
    Home,
    MeasuresListByGroupView,
    MeasureDetailView,
    HeroCssView,
    ContactPersonListView,
    MeasuresListByGroupAjaxView,
    ContactPersonRevealEmailView,
    ContactPersonRevealPhoneView,
    MdescView,
    MethodView,
)

from map.views import (
    MapView,
    MapBoundsView,
    KDKLinesView,
    PovIVWPolygonsView,
    MapFeatureMeasuresView,
    PovIVWHoverView,
    KDKHoverView,
)

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", Home.as_view(), name="home"),
    path("katalog/", MeasuresListByGroupView.as_view(), name="groups-all"),
    path("mdesc/", MdescView.as_view(), name="mdesc"),
    path(
        "groups/group-<int:pk>/", MeasuresListByGroupView.as_view(), name="group-filter"
    ),
    path("measure/<int:pk>/", MeasureDetailView.as_view(), name="measure-detail"),
    path("contacts/", ContactPersonListView.as_view(), name="contacts"),
    path("metodika/", MethodView.as_view(), name="method"),
    path("markdownx/", include("markdownx.urls")),
    # path("<slug:slug>/", views.page_detail, name="page_detail"),
    path("css/hero/images-<int:pk>.css", HeroCssView.as_view(), name="hero_css"),
    path("groups/ajax/", MeasuresListByGroupAjaxView.as_view(), name="groups-all-ajax"),
    path(
        "measures/group/<int:pk>/ajax/",
        MeasuresListByGroupAjaxView.as_view(),
        name="measures-by-group-ajax",
    ),
    path(
        "contacts/email/<int:pk>/reveal/",
        ContactPersonRevealEmailView.as_view(),
        name="email-reveal",
    ),
    path(
        "contacts/phone/<int:pk>/reveal/",
        ContactPersonRevealPhoneView.as_view(),
        name="phone-reveal",
    ),
    path("map/", MapView.as_view(), name="map"),
    path("map/bounds/", MapBoundsView.as_view(), name="map_bounds"),
    path("map/lines/", KDKLinesView.as_view(), name="map_lines"),
    path(
        "map/feature/<str:feature_type>/<int:feature_id>/",
        MapFeatureMeasuresView.as_view(),
        name="map_feature_measures",
    ),
    path(
        "map/hover/poviv-w/<int:feature_id>/",
        PovIVWHoverView.as_view(),
        name="povivw-hover",
    ),
    path(
        "map/hover/kdk/<int:feature_id>/",
        KDKHoverView.as_view(),
        name="kdk-hover",
    ),
]

urlpatterns += [
    path("i18n/set_language/", set_language, name="set_language"),
    path("map/polygons/", PovIVWPolygonsView.as_view(), name="map_polygons",),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
