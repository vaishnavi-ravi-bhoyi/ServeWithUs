from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Volunteer, Organizer, Event, EventVolunteer
from django.db import connection
# -----------------------------
# Static Pages
# -----------------------------
def index(request):
    return render(request, 'core/index.html')

def signup(request):
    return render(request, 'core/signup.html')


# -----------------------------
# Volunteer Registration
# -----------------------------
def vol_reg(request):
    if request.method == 'POST':
        volunteer = Volunteer.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone_number=request.POST.get('phone_number'),
            dob=request.POST.get('dob'),
            gender=request.POST.get('gender'),
            occupation=request.POST.get('occupation'),
            district=request.POST.get('district'),
            password=request.POST.get('password')
        )

        # Example: auto‑register to fixed events
        fixed_events = Event.objects.filter(event_id__in=[1, 2])
        volunteer.registered_events.set(fixed_events)

        messages.success(request, "Volunteer registered successfully!")
        return redirect('login_volunteer')

    return render(request, 'core/vol_reg.html')


# -----------------------------
# Volunteer Login
# -----------------------------
def login_volunteer(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            volunteer = Volunteer.objects.get(email=email, password=password)
            messages.success(request, "Login successful!")
            return redirect('volunteer_dashboard', volunteer_id=volunteer.volunteer_id)
        except Volunteer.DoesNotExist:
            messages.error(request, "Invalid email or password.")

    return render(request, 'core/login_volunteer.html')


# -----------------------------
# Volunteer Dashboard
# -----------------------------
from django.db import connection

def volunteer_dashboard(request, volunteer_id):
    volunteer = get_object_or_404(Volunteer, pk=volunteer_id)

    if request.method == 'POST':
        event_id = request.POST.get('event_id')
        event = get_object_or_404(Event, pk=event_id)

        # Insert into event_volunteer
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT IGNORE INTO event_volunteer (event_id, volunteer_id) VALUES (%s, %s)",
                [event.event_id, volunteer.volunteer_id]
            )
            # Update volunteer.event_count
            cursor.execute(
                "UPDATE volunteer SET event_count = (SELECT COUNT(*) FROM event_volunteer WHERE volunteer_id = %s) WHERE volunteer_id = %s",
                [volunteer.volunteer_id, volunteer.volunteer_id]
            )

        messages.success(request, f"You have registered for {event.event_name}!")
        return redirect('volunteer_dashboard', volunteer_id=volunteer.volunteer_id)

    # ✅ Show only events NOT registered by this volunteer
    events = Event.objects.exclude(eventvolunteer__volunteer=volunteer)

    # Registered events + count
    registered_events = Event.objects.filter(eventvolunteer__volunteer=volunteer)
    registered_count = registered_events.count()

    return render(request, 'core/volunteer_dashboard.html', {
        'volunteer': volunteer,
        'events': events,                # only unregistered events
        'registered_events': registered_events,
        'registered_count': registered_count
    })
# -----------------------------
# Volunteer Profile
# -----------------------------
def volunteer_profile(request, volunteer_id):
    volunteer = get_object_or_404(Volunteer, pk=volunteer_id)
    events = volunteer.registered_events.all()
    return render(request, 'core/volunteer_profile.html', {
        'volunteer': volunteer,
        'events': events
    })


# -----------------------------
# Organizer Registration
# -----------------------------
def org_reg(request):
    if request.method == 'POST':
        organizer = Organizer.objects.create(
            organization=request.POST.get('organization'),
            email=request.POST.get('email'),
            phone_number=request.POST.get('phone_number'),
            password=request.POST.get('password'),
            description=request.POST.get('description'),
            event_count=0
        )

        messages.success(request, "Organizer registered successfully!")
        return redirect('organizer_dashboard', organizer_id=organizer.organizer_id)

    return render(request, 'core/org_reg.html')


# -----------------------------
# Organizer Login
# -----------------------------
def login_organizer(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            organizer = Organizer.objects.get(email=email, password=password)
            messages.success(request, "Login successful!")
            return redirect('organizer_dashboard', organizer_id=organizer.organizer_id)
        except Organizer.DoesNotExist:
            messages.error(request, "Invalid email or password.")

    return render(request, 'core/login_organizer.html')


# -----------------------------
# Organizer Dashboard
# -----------------------------
def organizer_dashboard(request, organizer_id):
    organizer = get_object_or_404(Organizer, pk=organizer_id)
    events = Event.objects.filter(organizer=organizer)
    return render(request, 'core/organizer_dashboard.html', {
        'organizer': organizer,
        'events': events
    })


# -----------------------------
# Create Event
# -----------------------------
def create_event(request, organizer_id):
    organizer = get_object_or_404(Organizer, pk=organizer_id)

    if request.method == 'POST':
        Event.objects.create(
            organizer=organizer,
            event_name=request.POST.get('event_name'),
            event_date=request.POST.get('event_date'),
            place=request.POST.get('place'),
            duration_days=request.POST.get('duration_days'),
            volunteer_count=request.POST.get('volunteer_count'),
            descr=request.POST.get('descr')
        )

        # Update organizer’s event_count
        organizer.event_count = organizer.events.count()
        organizer.save()

        messages.success(request, "Event created successfully!")
        return redirect('organizer_dashboard', organizer_id=organizer.organizer_id)

    return render(request, 'core/create_event.html', {'organizer': organizer})

   