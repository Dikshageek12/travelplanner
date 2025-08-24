from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
    path('my-destinations/', views.my_destinations_view, name='my_destinations'),
    path('ai-trip-planner/', views.ai_trip_planner_view, name='ai_trip_planner'),
    path('trip/<int:trip_id>/', views.trip_detail_view, name='trip_detail'),
    path('trip/<int:trip_id>/delete/', views.delete_trip_view, name='delete_trip'),
]
