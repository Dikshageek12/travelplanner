from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class TripPlan(models.Model):
    BUDGET_CHOICES = [
        ('budget', 'Budget ($500-1000)'),
        ('mid-range', 'Mid-range ($1000-2500)'),
        ('luxury', 'Luxury ($2500-5000)'),
        ('ultra-luxury', 'Ultra Luxury ($5000+)'),
    ]
    
    TRAVEL_STYLE_CHOICES = [
        ('solo', 'Solo Adventure'),
        ('couple', 'Romantic Getaway'),
        ('family', 'Family Vacation'),
        ('friends', 'Friends Trip'),
        ('business', 'Business + Leisure'),
    ]
    
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('booked', 'Booked'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trip_plans')
    title = models.CharField(max_length=200)
    destination = models.CharField(max_length=100)
    days = models.CharField(max_length=20)
    budget = models.CharField(max_length=20, choices=BUDGET_CHOICES)
    transportation = models.CharField(max_length=50)
    travel_style = models.CharField(max_length=20, choices=TRAVEL_STYLE_CHOICES)
    accommodation = models.CharField(max_length=50)
    interests = models.TextField()  # Store as comma-separated values
    special_requirements = models.TextField(blank=True)
    ai_generated_plan = models.TextField()  # Store the AI response
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.destination}"
    
    def get_interests_list(self):
        """Return interests as a list"""
        return [interest.strip() for interest in self.interests.split(',') if interest.strip()]
