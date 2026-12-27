from django.contrib import admin
from court.models import SportType

@admin.register(SportType)
class SportTypeAdmin(admin.ModelAdmin):
    list_display = ["name"]





