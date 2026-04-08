from django.shortcuts import render
from django.utils import timezone
from .models import Booking, Net

def home(request):
    # This gets the current time
    now = timezone.now()
    
    # This finds bookings happening RIGHT NOW
    live_players = Booking.objects.filter(
        date=now.date(),
        start_time__lte=now.time(),
        end_time__gte=now.time()
    )

    return render(request, 'bookings/booking.html', {
        'live_bookings': live_players,  # This MUST match the name in your HTML
        'nets': Net.objects.all()
    })