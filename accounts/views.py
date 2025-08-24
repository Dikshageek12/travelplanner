from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django import forms
import google.generativeai as genai
import os
from django.conf import settings
import markdown
from .models import TripPlan

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email'
    }))
    first_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your first name'
    }))
    last_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your last name'
    }))

    class Meta:
        model = User
        fields = ("first_name", "last_name", "username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Choose a username'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Create a password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password'
        })

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        if commit:
            user.save()
        return user

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your username'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })

class EditProfileForm(forms.ModelForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email'
    }))
    first_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your first name'
    }))
    last_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your last name'
    }))

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].required = True
        self.fields['last_name'].required = True
        self.fields['email'].required = True

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('/accounts/dashboard/')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Login the user and add welcome message
            login(request, user)
            username = form.cleaned_data.get('username')
            messages.success(request, f'Welcome {username}! Your account has been created successfully.')
            return redirect('/accounts/dashboard/')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/accounts/dashboard/')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                # Add success message that will show on dashboard
                messages.success(request, f'Welcome back, {user.first_name or username}!')
                # Debug print to see if we reach this point
                print(f"User {username} logged in successfully, redirecting to dashboard")
                # Redirect directly to dashboard
                next_page = request.GET.get('next')
                if next_page:
                    return redirect(next_page)
                return redirect('/accounts/dashboard/')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('travel:home')

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')

@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        form = EditProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('accounts:profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = EditProfileForm(instance=request.user)
    
    return render(request, 'accounts/edit_profile.html', {'form': form})

@login_required
def dashboard_view(request):
    # Sample data for dashboard
    user_stats = {
        'trips_planned': 5,
        'destinations_visited': 12,
        'favorite_destinations': 8,
        'total_savings': 2500
    }
    
    # Recent activities
    recent_activities = [
        {'action': 'Saved destination', 'item': 'Paris, France', 'date': '2 days ago'},
        {'action': 'Planned trip', 'item': 'Tokyo Adventure', 'date': '1 week ago'},
        {'action': 'Joined group', 'item': 'Europe Explorers', 'date': '2 weeks ago'},
        {'action': 'Reviewed destination', 'item': 'Bali, Indonesia', 'date': '3 weeks ago'},
    ]
    
    # Recommended destinations
    recommended_destinations = [
        {
            'name': 'Rome, Italy',
            'description': 'Ancient history meets modern charm',
            'image': 'rome.jpg',
            'price': '$1,399',
            'rating': 4.9
        },
        {
            'name': 'Santorini, Greece',
            'description': 'Stunning sunsets and white architecture',
            'image': 'santorini.jpg',
            'price': '$1,599',
            'rating': 4.8
        },
        {
            'name': 'Dubai, UAE',
            'description': 'Luxury and innovation in the desert',
            'image': 'dubai.jpg',
            'price': '$1,799',
            'rating': 4.7
        }
    ]
    
    context = {
        'user_stats': user_stats,
        'recent_activities': recent_activities,
        'recommended_destinations': recommended_destinations
    }
    
    return render(request, 'accounts/dashboard.html', context)

@login_required
def my_destinations_view(request):
    # Get user's saved trip plans
    saved_trips = TripPlan.objects.filter(user=request.user)
    
    return render(request, 'accounts/my_destinations.html', {'saved_trips': saved_trips})

@login_required
def trip_detail_view(request, trip_id):
    # Get the specific trip plan for the logged-in user
    trip = get_object_or_404(TripPlan, id=trip_id, user=request.user)
    
    # Convert the AI response to HTML for display
    ai_response_html = markdown.markdown(trip.ai_generated_plan)
    
    # Prepare trip data for template
    trip_data = {
        'trip_id': trip.id,
        'destination': trip.destination,
        'days': trip.days,
        'budget': trip.budget,
        'transportation': trip.transportation,
        'travel_style': trip.travel_style,
        'accommodation': trip.accommodation,
        'interests': trip.get_interests_list(),
        'special_requirements': trip.special_requirements,
        'status': trip.status,
        'created_at': trip.created_at,
    }
    
    return render(request, 'accounts/trip_detail.html', {
        'trip': trip,
        'trip_data': trip_data,
        'ai_response': ai_response_html
    })

@login_required
def delete_trip_view(request, trip_id):
    # Get the specific trip plan for the logged-in user
    trip = get_object_or_404(TripPlan, id=trip_id, user=request.user)
    
    if request.method == 'POST':
        trip_title = trip.title
        trip.delete()
        messages.success(request, f'Trip "{trip_title}" has been deleted successfully.')
        return redirect('accounts:my_destinations')
    
    return render(request, 'accounts/confirm_delete.html', {'trip': trip})

@login_required
def ai_trip_planner_view(request):
    if request.method == 'POST':
        # Get form data
        destination = request.POST.get('destination')
        days = request.POST.get('days')
        budget = request.POST.get('budget')
        transportation = request.POST.get('transportation')
        travel_style = request.POST.get('travel_style')
        accommodation = request.POST.get('accommodation')
        interests = request.POST.getlist('interests')
        special_requirements = request.POST.get('special_requirements', '')
        
        # Validate required fields
        if not all([destination, days, budget, transportation, travel_style, accommodation]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'accounts/ai_trip_planner.html')
        
        try:
            # Configure Gemini API
            api_key = getattr(settings, 'GEMINI_API_KEY', '')
            if not api_key:
                messages.error(request, 'Gemini API key is not configured. Please check your settings.')
                return render(request, 'accounts/ai_trip_planner.html')
            
            genai.configure(api_key=api_key)
            
            # Create the model - using Gemini 2.5 Pro
            model = genai.GenerativeModel('gemini-2.5-flash')
            
            # Build the prompt
            interests_str = ', '.join(interests) if interests else 'general sightseeing'
            
            prompt = f"""
            Create a detailed travel itinerary for a trip with the following specifications:
            
            Destination: {destination}
            Duration: {days}
            Budget Category: {budget}
            Transportation: {transportation}
            Travel Style: {travel_style}
            Accommodation Type: {accommodation}
            Interests: {interests_str}
            Special Requirements: {special_requirements}
            
            Please provide a comprehensive travel plan that includes:
            1. A brief overview of the destination
            2. Day-by-day itinerary with specific activities and attractions
            3. Recommended accommodations in the specified category
            4. Transportation suggestions within the destination
            5. Food and dining recommendations
            6. Budget breakdown with estimated costs
            7. Packing suggestions
            8. Important travel tips and local customs
            9. Best time to visit information
            10. Emergency contacts and important information
            
            Format the response in a clear, well-structured manner with headings and bullet points.
            Make the itinerary practical, engaging, and tailored to the specified budget and interests.
            """
            
            # Generate response
            response = model.generate_content(prompt)
            ai_response = response.text
            
            # Convert markdown to HTML for better display
            ai_response_html = markdown.markdown(ai_response)
            
            # Save the trip plan to database
            interests_str = ', '.join(interests) if interests else ''
            title = f"{destination} Trip - {days}"
            
            trip_plan = TripPlan.objects.create(
                user=request.user,
                title=title,
                destination=destination,
                days=days,
                budget=budget,
                transportation=transportation,
                travel_style=travel_style,
                accommodation=accommodation,
                interests=interests_str,
                special_requirements=special_requirements,
                ai_generated_plan=ai_response,
                status='planned'
            )
            
            # Prepare trip data for template
            trip_data = {
                'trip_id': trip_plan.id,
                'destination': destination,
                'days': days,
                'budget': budget,
                'transportation': transportation,
                'travel_style': travel_style,
                'accommodation': accommodation,
                'interests': interests,
                'special_requirements': special_requirements,
            }
            
            return render(request, 'accounts/ai_trip_result.html', {
                'trip_data': trip_data,
                'ai_response': ai_response_html
            })
            
        except Exception as e:
            error_message = str(e)
            print(f"AI Trip Planner Error: {error_message}")  # Debug print
            if "API_KEY" in error_message.upper():
                messages.error(request, 'There was an issue with the API key. Please check your Gemini API key configuration.')
            elif "QUOTA" in error_message.upper() or "LIMIT" in error_message.upper():
                messages.error(request, 'API quota exceeded. Please try again later.')
            elif "NETWORK" in error_message.upper() or "CONNECTION" in error_message.upper():
                messages.error(request, 'Network error. Please check your internet connection and try again.')
            else:
                messages.error(request, f'Sorry, there was an error generating your trip plan. Please try again later. Error: {error_message}')
            return render(request, 'accounts/ai_trip_planner.html')
    
    return render(request, 'accounts/ai_trip_planner.html')
