from django.contrib import admin
from .models import Venue, Tent, Decoration, Booking

admin.site.register(Venue)
admin.site.register(Tent)
admin.site.register(Decoration)
admin.site.register(Booking)
