from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views.signup, name='signup'),
    #path('login/',views.login,name='login'),

    # Volunteer routes
    path('volunteer/register/', views.vol_reg, name='vol_reg'),
    path('login_volunteer/', views.login_volunteer, name='login_volunteer'),
    path('volunteer/dashboard/<int:volunteer_id>/', views.volunteer_dashboard, name='volunteer_dashboard'),
    path('volunteer/profile/<int:volunteer_id>/', views.volunteer_profile, name='volunteer_profile'),

    # Organizer routes
    path('organizer/register/', views.org_reg, name='org_reg'),
    path('login_organizer/', views.login_organizer, name='login_organizer'),
    path('organizer/dashboard/<int:organizer_id>/', views.organizer_dashboard, name='organizer_dashboard'),
    path('organizer/create_event/<int:organizer_id>/', views.create_event, name='create_event'),
]