from django.shortcuts import render

def home(request):
    """Home page view"""
    return render(request, 'travel/home.html')

def destinations(request):
    """Destinations page view"""
    destinations_data = [
        {
            'name': 'South Korea',
            'description': 'Modern cities, ancient palaces, delicious cuisine, and rich cultural heritage.',
            'image': 'images/southkorea.jpg',
            'price': '$1,199'
        },
        {
            'name': 'Tokyo, Japan',
            'description': 'A blend of modern technology and ancient traditions.',
            'image': 'images/tokyo.jpg',
            'price': '$1,499'
        },
        {
            'name': 'Bali, Indonesia',
            'description': 'Tropical paradise with beautiful beaches and rich culture.',
            'image': 'images/bali.jpg',
            'price': '$899'
        },
        {
            'name': 'New York, USA',
            'description': 'The city that never sleeps with endless possibilities.',
            'image': 'images/newyork.jpg',
            'price': '$1,199'
        }
    ]
    return render(request, 'travel/destinations.html', {'destinations': destinations_data})

def about(request):
    """About page view"""
    return render(request, 'travel/about.html')

def contact(request):
    """Contact page view"""
    return render(request, 'travel/contact.html')
