from django.contrib import admin
from .models import DisasterType, Guide, EmergencyHotline, Checklist

admin.site.register(DisasterType)
admin.site.register(Guide)
admin.site.register(EmergencyHotline)
admin.site.register(Checklist)
