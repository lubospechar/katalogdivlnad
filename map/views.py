import json
import logging
import math

from django.contrib.gis.db.models.functions import Transform
from django.contrib.gis.db.models.functions import AsGeoJSON
from django.contrib.gis.geos import Polygon
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponse
from django.urls import reverse
from django.views import View
from django.views.generic import TemplateView

from catalog.models import Measure
from .models import KDK, PovIVW

from django.db.models import F, Value, FloatField
from django.db.models.functions import Abs

logger = logging.getLogger("map.bounds")


from django.http import JsonResponse
from django.views import View

from .models import KDK, PovIVW

class MapView(TemplateView):
    template_name = "map/map.html"


KDK_F_LABELS = {
    1: "velmi nízké",
    2: "nízké",
    3: "spíše nízké",
    4: "střední",
    5: "spíše vysoké",
    6: "vysoké",
    7: "velmi vysoké",
}

POVIVW_F_LABELS = {
    1: "velmi nízká",
    2: "nízká",
    3: "spíše nízká",
    4: "střední",
    5: "spíše vysoká",
    6: "vysoká",
    7: "velmi vysoká",
}

KDK_F_LABELS = {
    1: "velmi nízké",
    2: "nízké",
    3: "spíše nízké",
    4: "střední",
    5: "spíše vysoké",
    6: "vysoké",
    7: "velmi vysoké",
}


class PovIVWHoverView(View):
    """
    Return information for a PovIVW polygon hover tooltip.
    """

    def get(self, request, feature_id):
        try:
            polygon = (
                PovIVW.objects
                .only("id", "chp_4", "mean_f")
                .get(pk=feature_id)
            )
        except PovIVW.DoesNotExist:
            return JsonResponse(
                {"error": "Polygon not found."},
                status=404,
            )

        f_class = polygon.get_f_class()

        f_value = (
            round(polygon.mean_f / 100.0, 2)
            if f_class is not None
            else None
        )

        return JsonResponse({
            "id": polygon.pk,
            "chp_4": polygon.chp_4,
            "f": f_value,
            "f_class": f_class,
            "f_class_label": POVIVW_F_LABELS.get(f_class),
        })


class KDKHoverView(View):
    """
    Return information for a KDK line hover tooltip.
    """

    def get(self, request, feature_id):
        try:
            kdk = (
                KDK.objects
                .only(
                    "id",
                    "fid_kdk",
                    "arcid",
                    "chp_4",
                    "naz_tok",
                    "f_kdk",
                )
                .get(pk=feature_id)
            )
        except KDK.DoesNotExist:
            return JsonResponse(
                {"error": "KDK line not found."},
                status=404,
            )

        f_class = kdk.get_f_class()

        f_value = (
            round(kdk.f_kdk / 100.0, 2)
            if f_class is not None
            else None
        )

        return JsonResponse({
            "id": kdk.pk,
            "fid_kdk": kdk.fid_kdk,
            "arcid": kdk.arcid,
            "chp_4": kdk.chp_4,
            "naz_tok": kdk.naz_tok,
            "f": f_value,
            "f_class": f_class,
            "f_class_label": KDK_F_LABELS.get(f_class),
        })





class MapBoundsView(View):

    def get(self, request, *args, **kwargs):
        try:
            west, south, east, north = map(
                float,
                request.GET["bbox"].split(",")
            )
        except (KeyError, ValueError):
            return HttpResponseBadRequest("Invalid bbox")

        bbox = Polygon.from_bbox((west, south, east, north))
        bbox.srid = 4326
        bbox.transform(5514)

        count = KDK.objects.filter(
            geom__intersects=bbox
        ).count()

        logger.info("KDK: %s features", count)

        return JsonResponse({"count": count})





class KDKLinesView(View):
    """
    Return KDK line geometries within the map bounds.

    Coordinate reference system:
    Input: EPSG:4326
    Database: EPSG:5514
    Output: EPSG:4326

    Include F_KDK values and calculated risk categories (1-7).
    The feature limit is provided by the frontend.
    """

    DEFAULT_FEATURE_LIMIT = 20000

    def get(self, request, *args, **kwargs):
        # Parse bounding box
        try:
            west, south, east, north = map(
                float,
                request.GET["bbox"].split(",")
            )
        except (KeyError, ValueError):
            return JsonResponse(
                {"error": "Invalid bbox"},
                status=400,
            )

        if (
            not all(math.isfinite(v) for v in (west, south, east, north))
            or west >= east
            or south >= north
        ):
            return JsonResponse(
                {"error": "Invalid bbox"},
                status=400,
            )

        # Parse frontend feature limit
        try:
            line_limit = int(
                request.GET.get(
                    "line_limit",
                    self.DEFAULT_FEATURE_LIMIT,
                )
            )
        except (ValueError, TypeError):
            return JsonResponse(
                {"error": "Invalid line_limit"},
                status=400,
            )

        if line_limit < 1:
            return JsonResponse(
                {"error": "line_limit must be greater than zero"},
                status=400,
            )

        # Transform map bounds to database CRS
        bbox = Polygon.from_bbox(
            (west, south, east, north)
        )
        bbox.srid = 4326
        bbox.transform(5514)

        # Find intersecting KDK lines
        queryset = KDK.objects.filter(
            geom__intersects=bbox
        )

        count = queryset.count()

        # Respect the frontend limit
        if count > line_limit:
            return JsonResponse({
                "type": "FeatureCollection",
                "features": [],
                "count": count,
                "too_many": True,
            })

        # Transform geometries to GeoJSON coordinates
        queryset = queryset.annotate(
            geometry_json=AsGeoJSON(
                Transform("geom", 4326),
                precision=6,
            )
        ).only(
            "id",
            "naz_tok",
            "arcid",
            "f_kdk",
        )

        features = []

        for kdk in queryset.iterator(chunk_size=500):
            features.append({
                "type": "Feature",
                "id": kdk.pk,
                "geometry": json.loads(
                    kdk.geometry_json
                ),
                "properties": {
                    "naz_tok": kdk.naz_tok,
                    "arcid": kdk.arcid,
                    "f_kdk": kdk.f_kdk,
                    "f_class": kdk.get_f_class(),
                },
            })

        return JsonResponse({
            "type": "FeatureCollection",
            "features": features,
            "count": count,
            "too_many": False,
        })




class PovIVWPolygonsView(View):
    """
    Return PovIV_W polygon geometries within the map bounds.

    Coordinate reference system:
    Input: EPSG:4326
    Database: EPSG:5514
    Output: EPSG:4326

    The feature limit is provided by the frontend.
    """

    DEFAULT_FEATURE_LIMIT = 5000

    def get(self, request, *args, **kwargs):
        # Parse bounding box
        try:
            west, south, east, north = map(
                float,
                request.GET["bbox"].split(",")
            )
        except (KeyError, ValueError):
            return JsonResponse(
                {"error": "Invalid bbox"},
                status=400,
            )

        if (
            not all(math.isfinite(v) for v in (west, south, east, north))
            or west >= east
            or south >= north
        ):
            return JsonResponse(
                {"error": "Invalid bbox"},
                status=400,
            )

        # Parse frontend feature limit
        try:
            polygon_limit = int(
                request.GET.get(
                    "polygon_limit",
                    self.DEFAULT_FEATURE_LIMIT,
                )
            )
        except (ValueError, TypeError):
            return JsonResponse(
                {"error": "Invalid polygon_limit"},
                status=400,
            )

        if polygon_limit < 1:
            return JsonResponse(
                {"error": "polygon_limit must be greater than zero"},
                status=400,
            )

        # Transform map bounds to database CRS
        bbox = Polygon.from_bbox(
            (west, south, east, north)
        )
        bbox.srid = 4326
        bbox.transform(5514)

        # Find intersecting polygons
        queryset = PovIVW.objects.filter(
            geom__intersects=bbox
        )

        count = queryset.count()

        # Respect the frontend limit
        if count > polygon_limit:
            return JsonResponse({
                "type": "FeatureCollection",
                "features": [],
                "count": count,
                "too_many": True,
            })

        # Transform geometries to GeoJSON coordinates
        queryset = queryset.annotate(
            geometry_json=AsGeoJSON(
                Transform("geom", 4326),
                precision=9,
            )
        ).only("id", "mean_f")

        features = []

        for polygon in queryset.iterator(chunk_size=100):
            features.append(
                {
                    "type": "Feature",
                    "id": polygon.pk,
                    "geometry": json.loads(polygon.geometry_json),
                    "properties": {
                        "mean_f": polygon.mean_f,
                        "f_class": polygon.get_f_class(),
                    },
                }
            )

        return JsonResponse({
            "type": "FeatureCollection",
            "features": features,
            "count": count,
            "too_many": False,
        })







class MapFeatureMeasuresView(View):
    """
    Return polygon details and its 10 best measures in one HTTP response.

    Polygon details use the same keys as PovIVWHoverView.
    KDK features return no measures.
    """

    MEASURE_LIMIT = 10

    def get(self, request, feature_type, feature_id):
        if feature_type == "kdk":
            if not KDK.objects.filter(pk=feature_id).exists():
                return JsonResponse(
                    {"error": "KDK feature not found."},
                    status=404,
                )

            layer_name = "KDK"
            polygon_data = None
            measures = []

        elif feature_type == "poviv_w":
            try:
                polygon = (
                    PovIVW.objects
                    .only(
                        "id",
                        "chp_4",
                        "mean_f",
                        "mean_w_skl",
                        "mean_w_lan",
                        "mean_w_cn",
                        "w_conn",
                    )
                    .get(pk=feature_id)
                )
            except PovIVW.DoesNotExist:
                return JsonResponse(
                    {"error": "PovIV_W feature not found."},
                    status=404,
                )

            layer_name = "PovIV_W"
            f_class = polygon.get_f_class()

            # Same detail structure as PovIVWHoverView,
            # extended with the four W parameters.
            polygon_data = {
                "id": polygon.pk,
                "chp_4": polygon.chp_4,
                "f": (
                    round(polygon.mean_f / 100.0, 2)
                    if f_class is not None
                    else None
                ),
                "f_class": f_class,
                "f_class_label": POVIVW_F_LABELS.get(f_class),
                "w": {
                    "slope": (
                        round(polygon.mean_w_skl, 2)
                        if polygon.mean_w_skl is not None
                        else None
                    ),
                    "landuse": (
                        round(polygon.mean_w_lan, 2)
                        if polygon.mean_w_lan is not None
                        else None
                    ),
                    "cn": (
                        round(polygon.mean_w_cn, 2)
                        if polygon.mean_w_cn is not None
                        else None
                    ),
                    "connectivity": (
                        round(polygon.w_conn, 2)
                        if polygon.w_conn is not None
                        else None
                    ),
                },
            }

            scores = (
                polygon.get_measures_by_score()
                .filter(score__isnull=False)
                [:self.MEASURE_LIMIT]
            )

            measures = [
                {
                    "id": result.measure_id,
                    "name": result.measure.measure_name,
                    "url": reverse(
                        "measure-detail",
                        kwargs={"pk": result.measure_id},
                    ),
                    "score": round(result.score, 2),
                    "score_100": (
                        round(result.score_100)
                        if result.score_100 is not None
                        else None
                    ),
                }
                for result in scores
            ]

        else:
            return JsonResponse(
                {"error": "Unsupported feature type."},
                status=400,
            )

        response = JsonResponse({
            "feature_type": feature_type,
            "feature_id": feature_id,
            "layer": layer_name,
            "feature_score": None,
            "polygon": polygon_data,
            "measures": measures,
        })

        response["Cache-Control"] = "no-store"
        return response
