from django.contrib import admin

from court.models import Court, SportType


@admin.register(SportType)
class SportTypeAdmin(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(Court)
class CourtAdmin(admin.ModelAdmin):
    list_display = ["name"]
