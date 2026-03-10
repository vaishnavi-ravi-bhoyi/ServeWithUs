
from django.contrib import admin
from .models import Volunteer,Organizer, Event, EventVolunteer

admin.site.register(Volunteer)
admin.site.register(Organizer)
admin.site.register(Event)
admin.site.register(EventVolunteer)