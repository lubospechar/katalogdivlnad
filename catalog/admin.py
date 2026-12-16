from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import (
    Page,
    Group,
    Advantage,
    Disadvantage,
    OptionName,
    Option,
    ImpactCategory,
    ImpactDetail,
    Measure,
    Example,
    MeasureImage,
    ContactPerson,
    Reference,
    Dzes,
    Pph,
    NatureRestorationLaw, BoxName,
    MethodFile,
)

@admin.register(MethodFile)
class MethodFile(admin.ModelAdmin):
    list_display = ("file", "short_description_cs", "short_description_en")


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("title_cs", "title_en", "slug", "is_home")
    list_filter = ("is_home",)
    search_fields = ("title_cs", "title_en", "slug", "content_cs", "content_en")
    ordering = ("title_cs",)
    prepopulated_fields = {"slug": ("title_cs",)}
    save_on_top = True

    fieldsets = (
        ("Obecné", {
            "fields": ("slug", "is_home"),
        }),
        ("Čeština", {
            "fields": ("title_cs", "content_cs"),
        }),
        ("Angličtina", {
            "fields": ("title_en", "content_en"),
        }),
    )


class BaseAdmin(admin.ModelAdmin):
    """
    A base admin class that includes common functionality.
    """

    # Ensure model validation is applied before saving
    def save_model(self, request, obj, form, change):
        obj.clean()
        super().save_model(request, obj, form, change)


@admin.register(Group)
class GroupAdmin(BaseAdmin):
    """
    Admin configuration for the Group model.
    """

    # Admin list view configuration
    list_display = ("group_name_cs", "group_name_en", "__str__")
    list_filter = ("group_name_cs", "group_name_en")
    search_fields = ("group_name_cs", "group_name_en")
    ordering = ("group_name_cs",)

    # Admin form configuration
    fields = ("group_name_cs", "group_name_en")


@admin.register(Advantage)
class AdvantageAdmin(BaseAdmin):
    """
    Admin configuration for the Advantage model.
    """

    # Admin list view configuration
    list_display = ("advantage_description_cs", "advantage_description_en", "__str__")
    list_filter = ("advantage_description_cs", "advantage_description_en")
    search_fields = ("advantage_description_cs", "advantage_description_en")
    ordering = ("advantage_description_cs",)

    # Admin form configuration
    fields = ("advantage_description_cs", "advantage_description_en")


@admin.register(Disadvantage)
class DisadvantageAdmin(BaseAdmin):
    """
    Admin configuration for the Disadvantage model.
    """

    # Admin list view configuration
    list_display = (
        "disadvantage_description_cs",
        "disadvantage_description_en",
        "__str__",
    )
    list_filter = ("disadvantage_description_cs", "disadvantage_description_en")
    search_fields = ("disadvantage_description_cs", "disadvantage_description_en")
    ordering = ("disadvantage_description_cs",)

    # Admin form configuration
    fields = ("disadvantage_description_cs", "disadvantage_description_en")


class OptionInline(admin.TabularInline):
    """
    Inline configuration for the Option model within the OptionNameAdmin.
    Displays associated Option instances in the OptionName admin detail view.
    """
    model = Option
    extra = 1  # Number of empty forms to display
    fields = ("option_cs", "option_en", "order", "description_cs", "description_en")
    readonly_fields = ("id",)  # Make ID field readonly if needed


@admin.register(OptionName)
class OptionNameAdmin(BaseAdmin):
    """
    Admin configuration for the OptionName model.
    """

    list_display = ("id", "option_name_cs", "option_name_en", "__str__")
    list_filter = ("option_name_cs", "option_name_en")
    search_fields = ("option_name_cs", "option_name_en")
    ordering = ("option_name_cs",)
    inlines = [OptionInline]


@admin.register(Option)
class OptionAdmin(BaseAdmin):
    """
    Admin configuration for the Option model.
    """

    # Admin list view configuration
    list_display = ("id", "option_name", "option_cs", "option_en", "order", "__str__")
    list_filter = ("option_name",)
    search_fields = ("option_cs", "option_en", "description_cs", "description_en")
    ordering = ("option_name", "order")

    # Admin form configuration
    fields = (
        "option_name",
        "option_cs",
        "option_en",
        "order",
        "description_cs",
        "description_en",
    )
    readonly_fields = ("id",)


@admin.register(ImpactCategory)
class ImpactCategoryAdmin(BaseAdmin):
    """
    Admin configuration for the ImpactCategory model.
    """

    # Admin list view configuration
    list_display = (
        "id",
        "impact_category_name_cs",
        "impact_category_name_en",
        "__str__",
    )
    list_filter = ("impact_category_name_cs", "impact_category_name_en")
    search_fields = ("impact_category_name_cs", "impact_category_name_en")
    ordering = ("impact_category_name_cs",)

    # Admin form configuration
    fields = ("impact_category_name_cs", "impact_category_name_en")
    readonly_fields = ("id",)


@admin.register(ImpactDetail)
class ImpactDetailAdmin(BaseAdmin):
    """
    Admin configuration for the ImpactDetail model.
    """

    # Admin list view configuration
    list_display = (
        "id",
        "impact_category",
        "impact_detail_cs",
        "impact_detail_en",
        "__str__",
    )
    list_filter = ("impact_category",)
    search_fields = ("impact_detail_cs", "impact_detail_en")
    ordering = ("impact_category", "impact_detail_cs")

    # Admin form configuration
    fields = (
        "impact_category",
        "impact_detail_cs",
        "impact_detail_en",
    )
    readonly_fields = ("id",)


@admin.register(ContactPerson)
class ContactPersonAdmin(admin.ModelAdmin):
    # Co se zobrazuje v seznamu
    list_display = ("last_name", "first_name", "expertise_cs", "email", "phone")
    list_display_links = ("last_name",)

    # Vyhledávání
    search_fields = (
        "first_name",
        "last_name",
        "email",
        "phone",
    )

    # Defaultní řazení
    ordering = ("last_name", "first_name")

    # Hezčí rozložení polí v detailu
    fieldsets = (
        (
            _("Name"),
            {
                "fields": (
                    ("title_before", "title_after"),
                    ("first_name", "last_name"),
                )
            },
        ),
        (
            _("Contact"),
            {
                "fields": (
                    "email",
                    "phone",
                )
            },
        ),
        (
            _("Other"),
            {
                "fields": (
                    "expertise_cs",
                    "expertise_en",
                )
            },
        ),
    )


@admin.register(Measure)
class MeasureAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Measure model.
    """

    # Fields displayed in the list view
    list_display = (
        "measure_name_cs",
        "measure_name_en",
        "code",
        "price_czk_min",
        "price_czk_max",
        "price_eu_min",
        "price_eu_max",
        "f_score"
    )

    # Filters available in the sidebar
    list_filter = (
        "advantages",
        "disadvantages",
        "env",
        "potential",
        "size",
        "difficulty_of_implementation",
        "quantification",
        "time_horizon",
        "f_score"
    )

    # Fields to include in the search functionality
    search_fields = (
        "measure_name_cs",
        "measure_name_en",
        "code",
    )

    # Fields with autocomplete enabled for related models
    autocomplete_fields = (
        "advantages",
        "disadvantages",
        "env",
        "env_secondary",
        "potential",
        "size",
        "difficulty_of_implementation",
        "quantification",
        "time_horizon",
        "conflict",
        "impact_details",
        "other_impacts_details",
        "sdg",
        "unit",
        "contact_person",
    )

    # Organize fields into sections for better usability
    fieldsets = [
        (
            "Basic Information",
            {
                "fields": [
                    "groups",
                    "measure_name_cs",
                    "measure_name_en",
                    "code",
                    "advantages",
                    "disadvantages",
                    "f_score",
                    "p_conn",
                    "p_sklon",
                    "p_landuse",
                    "p_cn",
                ]
            },
        ),
        (
            "Price Details",
            {
                "fields": [
                    "price_czk_min",
                    "price_czk_max",
                    "price_eu_min",
                    "price_eu_max",
                    "unit",
                ],
            },
        ),
        (
            "Environmental Details",
            {
                "fields": [
                    "env",
                    "env_secondary",
                    "env_desc",
                ],
                "classes": ["collapse"],
            },
        ),
        (
            "Implementation and Complexity",
            {
                "fields": [
                    "potential",
                    "potential_scale",
                    "size",
                    "size_scale",
                    "difficulty_of_implementation",
                    "difficulty_of_implementation_scale",
                    "conditions_for_implementation_cs",
                    "conditions_for_implementation_en",
                    "pre_project_preparation"
                ],
                "classes": ["collapse"],
            },
        ),
        (
            "Effectiveness",
            {
                'fields': [
                    "quantification",
                    "quantification_scale",
                    "time_horizon",
                    "time_horizon_scale"
                ],
                "classes": ["collapse"],
            },
        ),
        (
            "Impact and Categories",
            {
                "fields": [
                    "impact_details",
                    "other_impacts_details",
                    "impact_desc_cs",
                    "impact_desc_en",
                ],
                "classes": ["collapse"],
            },
        ),
        (
            "Additional Information",
            {
                "fields": [
                    "sdg",
                    "interconnection",
                    "conflict",
                    "other_conflict_cs",
                    "other_conflict_en",
                    "references",
                    "contact_person",
                    "dzes",
                    "pph",
                    'invasion_cs',
                    'invasion_en',
                    'nature_restoration_law'
                ],
                "classes": ["collapse"],
            },
        ),
        (
            "Images and History",
            {
                "fields": [
                    "title_image",
                    "history_cs",
                    "history_en",
                ],
                "classes": ["collapse"],
            },
        ),
        (
            "Abstracts and Descriptions",
            {
                "fields": [
                    "abstract_cs",
                    "abstract_en",
                    "description_cs",
                    "description_en",
                ],
                "classes": ["collapse"],
            },
        ),
    ]

    # Display many-to-many fields horizontally for better usability
    filter_horizontal = (
        "advantages",
        "disadvantages",
        "env_secondary",
        "other_impacts_details",
        "sdg",
        "conflict",
        "interconnection",
        "references",
    )

    # Default ordering of records in the admin
    ordering = ("measure_name_cs", "code")


@admin.register(Example)
class ExampleAdmin(admin.ModelAdmin):
    """Admin configuration for the Example model."""

    # Fields displayed in the list view
    list_display = (
        "example_name",
        "measure",
        "location",
        "web",
    )

    # Filters available in the sidebar
    list_filter = (
        "location",
        "measure",
    )

    # Fields to include in the search functionality
    search_fields = (
        "example_name",
        "description_cs",
        "description_en",
        "web",
    )

    # Organize fields into collapsible sections in the detail view
    fieldsets = (
        (
            "General Information",
            {
                "fields": (
                    "example_name",
                    "measure",
                    "location",
                )
            },
        ),
        (
            "Descriptions",
            {
                "fields": ("description_cs", "description_en"),
                "classes": ("collapse",),  # Make this section collapsible
            },
        ),
        (
            "Web Information",
            {
                "fields": ("web",),
            },
        ),
    )

    # Preload related foreign key data to optimize database queries
    def get_queryset(self, request):
        """
        Optimize the query to preload related Measure objects (foreign key).
        """
        queryset = super().get_queryset(request)
        return queryset.select_related("measure")

    # Default ordering of records in the list view
    ordering = ("example_name",)

    # Autocomplete support for ForeignKey fields in the admin
    autocomplete_fields = ["measure"]


@admin.register(MeasureImage)
class MeasureImageAdmin(admin.ModelAdmin):
    """
    Admin configuration for the MeasureImage model.
    """

    # Admin list view configuration
    list_display = (
        "measure",
        "caption_cs",
        "caption_en",
        "author",
        "license",
    )
    list_filter = ("measure", "author", "license")
    search_fields = ("caption_cs", "caption_en", "author", "license")
    ordering = ("measure", "caption_cs")

    # Admin form configuration
    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "measure",
                    "original_image",
                ),
            },
        ),
        (
            "Captions",
            {
                "fields": ("caption_cs", "caption_en"),
                "classes": ("collapse",),
            },
        ),
        (
            "Author and License",
            {
                "fields": ("author", "license", "license_url"),
                "classes": ("collapse",),
            },
        ),
    )

@admin.register(Reference)
class ReferenceAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Reference model.
    """

    # Admin list view configuration
    list_display = ("reference", "url")
    search_fields = ("reference", "url")
    ordering = ("reference",)

    # Admin form configuration
    fields = ("reference", "url")


@admin.register(Dzes)
class DzesAdmin(admin.ModelAdmin):
    # Define the columns to display on the model's list page in the admin interface
    list_display = ('code', 'name_cs', 'name_en', 'url_cs', 'url_en')

    # Enable search functionality for code, Czech name, and English name fields
    search_fields = ('code', 'name_cs', 'name_en')

    # Add filtering options by code
    list_filter = ('code',)

    # Define the fields visible and editable in the form when creating or editing a record
    fields = ('code', 'name_cs', 'name_en', 'url_cs', 'url_en')

@admin.register(Pph)
class PptAdmin(admin.ModelAdmin):
    # Define the columns to display on the model's list page in the admin interface
    list_display = ('code', 'name_cs', 'name_en', 'url_cs', 'url_en')

    # Enable search functionality for code, Czech name, and English name fields
    search_fields = ('code', 'name_cs', 'name_en')

    # Add filtering options by code
    list_filter = ('code',)

    # Define the fields visible and editable in the form when creating or editing a record
    fields = ('code', 'name_cs', 'name_en', 'url_cs', 'url_en')

@admin.register(NatureRestorationLaw)
class NatureRestorationLaw(admin.ModelAdmin):
    # Define the columns to display on the model's list page in the admin interface
    list_display = ('code', 'name_cs', 'name_en', 'url_cs', 'url_en')
    # Enable search functionality for code, Czech name, and English name fields
    search_fields = ('code', 'name_cs', 'name_en')
    # Add filtering options by code
    list_filter = ('code',)
    # Define the fields visible and editable in the form when creating or editing a record
    fields = ('code', 'name_cs', 'name_en', 'url_cs', 'url_en')


@admin.register(BoxName)
class BoxNameAdmin(admin.ModelAdmin):
    list_display = ('box_number', 'name_cs', 'name_en', 'description_cs', 'description_en')
    list_editable = ('name_cs', 'name_en', 'description_cs', 'description_en')
