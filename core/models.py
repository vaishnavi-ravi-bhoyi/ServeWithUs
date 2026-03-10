from django.db import models
from django.utils import timezone

class Organizer(models.Model):
    organizer_id = models.AutoField(primary_key=True)
    organization = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    password = models.CharField(max_length=100)
    description = models.CharField(max_length=250)
    event_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'organizer'


class Event(models.Model):
    event_id = models.AutoField(primary_key=True)
    organizer = models.ForeignKey(
        Organizer,
        on_delete=models.CASCADE,
        db_column='organizer_id',
        related_name='events'
    )
    event_name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    event_date = models.DateField()
    duration_days = models.IntegerField()
    volunteer_count = models.IntegerField()
    descr = models.CharField(max_length=250)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'events'
        unique_together = ('place', 'event_date')


class Volunteer(models.Model):
    volunteer_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    dob = models.DateField()
    gender = models.CharField(max_length=10)
    occupation = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    event_count = models.IntegerField(default=0) 
    
    # ✅ ManyToMany using your existing join table
    registered_events = models.ManyToManyField(
        Event,
        through='EventVolunteer',
        related_name='volunteers'
    )

    class Meta:
        db_table = 'volunteer'

        
class EventVolunteer(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)

    class Meta:
        db_table = 'event_volunteer'
        unique_together = ('event', 'volunteer')