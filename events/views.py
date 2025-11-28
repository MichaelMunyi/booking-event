from django.shortcuts import render, redirect
from .models import Booking, Venue
from .forms import BookingForm
from django.core.exceptions import ObjectDoesNotExist

def home(request):
    venues = Venue.objects.all()
    form = BookingForm()
    return render(request, 'home.html', {'venues': venues, 'form': form})

def booking_success(request):
    return render(request, 'booking_success.html')

# events/views.py (Alternative book_event function)

def book_event(request):
    if request.method == 'POST':
        venue_id = request.POST.get('venue')
        new_venue_name = request.POST.get('new_venue_name')

        venue = None

        if new_venue_name and new_venue_name.strip():
            venue = Venue.objects.create(
                name=new_venue_name,
                location=request.POST.get('new_venue_location'),
                capacity=request.POST.get('new_venue_capacity') or 0
            )
        else:
            # Use a try-except block instead of get_object_or_404
            try:
                venue = Venue.objects.get(id=venue_id)
            except Venue.DoesNotExist:
                # If the venue doesn't exist, just go back to the home page
                return redirect('home')

        if venue:
            Booking.objects.create(
                event_type=request.POST.get('event_type'),
                venue=venue,
                tent=request.POST.get('tent'),
                decoration=request.POST.get('decoration'),
                event_date=request.POST.get('event_date'),
                customer_name=request.POST.get('customer_name'),
                customer_email=request.POST.get('customer_email'),
                customer_phone=request.POST.get('customer_phone'),
                number_of_guests=request.POST.get('number_of_guests')
            )
            return redirect('booking_success')

    return redirect('home')