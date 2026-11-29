import math

from django.contrib.gis.db import models
from django.db.models import F


class KDK(models.Model):
    """
    KDK hydrological dataset.

    Contains all original attributes from KDK.dbf
    and geometries from KDK.shp.

    Coordinate reference system: EPSG:5514 (S-JTSK).
    """

    # Catchment identifiers
    fid_poviv = models.BigIntegerField(
        db_column="FID_PovIV",
        null=True,
        blank=True,
    )

    globalid = models.CharField(
        db_column="globalid",
        max_length=38,
        null=True,
        blank=True,
    )

    # Hydrological identifiers
    chp_4 = models.CharField(
        db_column="chp_4",
        max_length=17,
        null=True,
        blank=True,
        db_index=True,
    )

    chp_u = models.CharField(
        db_column="chp_u",
        max_length=12,
        null=True,
        blank=True,
    )

    chp_d = models.CharField(
        db_column="chp_d",
        max_length=12,
        null=True,
        blank=True,
    )

    # Watercourse names
    naz_tok = models.CharField(
        db_column="naz_tok",
        max_length=50,
        null=True,
        blank=True,
        db_index=True,
    )

    naz_tok_2 = models.CharField(
        db_column="naz_tok_2",
        max_length=50,
        null=True,
        blank=True,
    )

    # Area attributes
    a_km2 = models.FloatField(
        db_column="a_km2",
        null=True,
        blank=True,
    )

    asum_km2 = models.FloatField(
        db_column="asum_km2",
        null=True,
        blank=True,
    )

    aa_km2 = models.FloatField(
        db_column="aa_km2",
        null=True,
        blank=True,
    )

    area = models.FloatField(
        db_column="Area",
        null=True,
        blank=True,
    )

    # KDK identifiers
    fid_kdk = models.BigIntegerField(
        db_column="FID_KDK",
        null=True,
        blank=True,
    )

    arcid = models.BigIntegerField(
        db_column="arcid",
        null=True,
        blank=True,
        db_index=True,
    )

    grid_code = models.BigIntegerField(
        db_column="grid_code",
        null=True,
        blank=True,
    )

    # Network topology
    from_node = models.BigIntegerField(
        db_column="from_node",
        null=True,
        blank=True,
    )

    to_node = models.BigIntegerField(
        db_column="to_node",
        null=True,
        blank=True,
    )

    # Additional attributes
    f_kdk = models.FloatField(
        db_column="F_KDK",
        null=True,
        blank=True,
    )

    shape_leng = models.FloatField(
        db_column="Shape_Leng",
        null=True,
        blank=True,
    )

    # Spatial geometry
    geom = models.MultiLineStringField(
        srid=5514,
        spatial_index=True,
    )

    class Meta:
        verbose_name = "KDK segment"
        verbose_name_plural = "KDK segments"

        indexes = [
            models.Index(
                fields=["fid_poviv"],
                name="kdk_fid_poviv_idx",
            ),
            models.Index(
                fields=["fid_kdk"],
                name="kdk_fid_kdk_idx",
            ),
            models.Index(
                fields=["from_node", "to_node"],
                name="kdk_nodes_idx",
            ),
        ]

    def __str__(self):
        return f"{self.naz_tok or 'Unnamed'} ({self.pk})"


    def get_f_class(self):
        """
        Return the KDK relative risk category (1-7).

        F_KDK values are converted from the 0-100 scale
        to the normalized 0-1 scale.

        Return None for missing, invalid or out-of-range values.
        """
        if self.f_kdk is None:
            return None

        f_value = self.f_kdk / 100.0

        if not math.isfinite(f_value) or not 0.0 <= f_value <= 1.0:
            return None

        if f_value < 0.10:
            return 1
        if f_value < 0.20:
            return 2
        if f_value < 0.30:
            return 3
        if f_value < 0.40:
            return 4
        if f_value < 0.50:
            return 5
        if f_value < 0.60:
            return 6

        return 7





class PovIVW(models.Model):

    """
    PovIV_W hydrological dataset.

    Contains all original attributes from PovIV_W.dbf
    and geometries from PovIV_W.shp.

    Coordinate reference system: EPSG:5514 (S-JTSK).
    """
    
    globalid = models.CharField(
        max_length=38, null=True, blank=True, db_index=True
    )

    chp_4 = models.CharField(
        max_length=17, null=True, blank=True, db_index=True
    )
    chp_u = models.CharField(max_length=12, null=True, blank=True)
    chp_d = models.CharField(max_length=12, null=True, blank=True)

    naz_tok = models.CharField(max_length=50, null=True, blank=True)
    naz_tok_2 = models.CharField(max_length=50, null=True, blank=True)

    a_km2 = models.FloatField(null=True, blank=True)
    asum_km2 = models.FloatField(null=True, blank=True)
    aa_km2 = models.FloatField(null=True, blank=True)

    area = models.FloatField(
        db_column="Area", null=True, blank=True
    )

    frequency = models.IntegerField(
        db_column="FREQUENCY", null=True, blank=True
    )

    mean_f = models.FloatField(
        db_column="MEAN_F", null=True, blank=True
    )
    mean_w_skl = models.FloatField(
        db_column="MEAN_W_skl", null=True, blank=True
    )
    mean_w_lan = models.FloatField(
        db_column="MEAN_W_lan", null=True, blank=True
    )
    mean_w_cn = models.FloatField(
        db_column="MEAN_W_CN", null=True, blank=True
    )
    w_conn = models.FloatField(
        db_column="W_conn", null=True, blank=True
    )

    shape_leng = models.FloatField(
        db_column="Shape_Leng", null=True, blank=True
    )
    shape_area = models.FloatField(
        db_column="Shape_Area", null=True, blank=True
    )

    geom = models.MultiPolygonField(
        srid=5514,
        spatial_index=True
    )

    class Meta:
        db_table = "map_poviv_w"
        verbose_name = "PovIV W"
        verbose_name_plural = "PovIV W"

    def __str__(self):
        return self.chp_4 or str(self.pk)

    def get_measures_by_score(self):
        """
        Return related measure scores ordered from highest to lowest.
        """
        return (
            self.measure_scores
            .select_related("measure")
            .order_by(F("score").desc(nulls_last=True), "measure_id")
        )


    def get_f_class(self):
        """
        Return the F risk category (1-7) for the polygon.

        Original MEAN_F values are stored on a 0-100 scale.
        The legend uses the normalized 0-1 scale.

        Return None for missing, non-finite or out-of-range values.
        """
        if self.mean_f is None:
            return None

        f_value = self.mean_f / 100.0

        if not math.isfinite(f_value) or not 0.0 <= f_value <= 1.0:
            return None

        if f_value < 0.10:
            return 1
        if f_value < 0.20:
            return 2
        if f_value < 0.30:
            return 3
        if f_value < 0.40:
            return 4
        if f_value < 0.50:
            return 5
        if f_value < 0.60:
            return 6

        return 7




class PovIVWMeasureScore(models.Model):
    """
    Calculated suitability score for a measure
    within a specific PovIV_W polygon.

    The score combines polygon characteristics,
    measure weights, and measure effectiveness.

    Each polygon-measure combination is unique.
    """

    polygon = models.ForeignKey(
        "PovIVW",
        on_delete=models.CASCADE,
        related_name="measure_scores",
    )

    measure = models.ForeignKey(
        "catalog.Measure",
        on_delete=models.CASCADE,
        related_name="polygon_scores",
    )

    score = models.FloatField(
        verbose_name="Calculated score",
        null=True,
        blank=True,
    )

    score_100 = models.FloatField(
        verbose_name="Normalized score (0-100)",
        null=True,
        blank=True,
    )

    calculated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "map_povivw_measure_score"

        verbose_name = "PovIV W measure score"
        verbose_name_plural = "PovIV W measure scores"

        constraints = [
            models.UniqueConstraint(
                fields=["polygon", "measure"],
                name="unique_povivw_measure_score",
            ),
        ]

        indexes = [
            models.Index(
                fields=["polygon", "-score"],
                name="povivw_score_idx",
            ),
        ]

    def __str__(self):
        return (
            f"Polygon {self.polygon_id} - "
            f"Measure {self.measure_id}: {self.score}"
        )

