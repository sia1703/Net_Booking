from django.contrib import admin
from .models import Booking, Net
from django.utils import timezone

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('player', 'net', 'date', 'start_time', 'end_time', 'is_live')
    list_filter = ('date', 'net')

    def is_live(self, obj):
        now = timezone.now()
        current_time = now.time()
        current_date = now.date()
        return obj.date == current_date and obj.start_time <= current_time <= obj.end_time
    is_live.boolean = True # Shows a green checkmark for live players
    is_live.short_description = 'Currently on Net'

admin.site.register(Net)