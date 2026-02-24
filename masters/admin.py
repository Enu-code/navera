from django.contrib import admin
from django.utils.html import mark_safe
from .models import Site, Location

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ('name', 'state', 'active')
    search_fields = ('name', 'state')
    list_filter = ('active', 'state')

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    # Added qr_preview to the list!
    list_display = ('name', 'site', 'floor', 'qr_token', 'qr_enabled', 'qr_preview')
    search_fields = ('name', 'qr_token')
    list_filter = ('qr_enabled', 'site')
    readonly_fields = ('qr_preview',)

    # 🌟 This turns the raw image link into a visible mini-picture!
    def qr_preview(self, obj):
        if obj.qr_image:
            return mark_safe(f'<a href="{obj.qr_image.url}" target="_blank"><img src="{obj.qr_image.url}" width="50" height="50" style="border-radius: 5px;"/></a>')
        return "-"
    qr_preview.short_description = 'QR Code'