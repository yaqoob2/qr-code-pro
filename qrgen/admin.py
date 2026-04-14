from django.contrib import admin
from .models import QRLog

@admin.register(QRLog)
class QRLogAdmin(admin.ModelAdmin):
    list_display = ('data', 'created_at')
    readonly_fields = ('created_at',)
