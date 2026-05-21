from django.contrib import admin

from .models import (
    Service,
    ServiceImage,
    Realisation,
    RealisationImage,
    Contact
)

# =========================
# IMAGES DES SERVICES
# =========================

class ServiceImageInline(admin.TabularInline):
    model = ServiceImage
    extra = 1


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):

    list_display = (
        'nom',
        'slug'
    )

    prepopulated_fields = {
        'slug': ('nom',)
    }

    inlines = [
        ServiceImageInline
    ]


# =========================
# IMAGES DES REALISATIONS
# =========================

class RealisationImageInline(admin.TabularInline):
    model = RealisationImage
    extra = 1


@admin.register(Realisation)
class RealisationAdmin(admin.ModelAdmin):

    list_display = (
        'titre',
        'lieu',
        'date_realisation'
    )

    list_filter = (
        'services',
        'date_realisation'
    )

    search_fields = (
        'titre',
        'lieu'
    )

    prepopulated_fields = {
        'slug': ('titre',)
    }

    filter_horizontal = (
        'services',
    )

    inlines = [
        RealisationImageInline
    ]


# =========================
# CONTACTS
# =========================

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'nom',
        'email',
        'telephone',
        'service',
        'date_creation'
    )

    list_filter = (
        'service',
        'date_creation'
    )

    search_fields = (
        'nom',
        'email',
        'telephone'
    )
