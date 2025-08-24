# TripGenie - AI-Powered Travel Planning

🧞‍♂️ **TripGenie** is an intelligent travel planning application that uses AI to create personalized travel itineraries based on your preferences, budget, and interests.

## ✨ Features

- **AI Trip Planning**: Powered by Google Gemini AI for intelligent travel recommendations
- **User Authentication**: Complete signup/login system with profile management
- **Personalized Itineraries**: Custom trip plans based on budget, duration, transportation, and interests
- **Trip Management**: Save, view, and delete your AI-generated travel plans
- **Destination Gallery**: Browse curated destinations with high-quality images
- **Responsive Design**: Modern UI built with Bootstrap 5
- **Real-time Planning**: Instant AI-generated itineraries

## 🛠️ Technology Stack

- **Backend**: Django 5.2.4
- **AI Integration**: Google Generative AI (Gemini 2.5 Flash)
- **Frontend**: Bootstrap 5.3.2, HTML5, CSS3, JavaScript
- **Database**: SQLite (development)
- **Environment**: Python 3.13.3

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Dikshageek12/travelplanner.git
   cd travelplanner
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install django google-generativeai python-dotenv markdown
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```
   GEMINI_API_KEY=your_google_gemini_api_key_here
   SECRET_KEY=your_django_secret_key_here
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start development server**
   ```bash
   python manage.py runserver
   ```

8. **Visit http://127.0.0.1:8000** to see TripGenie in action!

## 🧞‍♂️ How It Works

1. **Sign Up/Login**: Create your account or log in
2. **AI Trip Planner**: Access the AI trip planner from your dashboard
3. **Make Your Wish**: Enter your destination, budget, duration, and preferences
4. **Magic Happens**: Our AI genie creates a personalized itinerary instantly
5. **Save & Manage**: Save your trips and manage them from "My Destinations"

## 📱 Key Pages

- **Home**: Landing page with features and destination preview
- **AI Trip Planner**: Core AI functionality for trip generation
- **My Destinations**: Manage saved trips with CRUD operations
- **Profile**: User profile management and settings
- **Destinations**: Browse featured destinations
- **About**: Learn about TripGenie's AI-powered approach

## 🎨 Features Highlights

- **Intelligent AI**: Uses Google Gemini for contextual travel planning
- **User-Friendly**: Intuitive interface with clear navigation
- **Personalization**: Tailored recommendations based on user input
- **Modern Design**: Clean, responsive UI with magical theme
- **Complete CRUD**: Full trip management functionality

## 🔧 Configuration

The application uses environment variables for sensitive data:
- `GEMINI_API_KEY`: Google Gemini API key for AI functionality
- `SECRET_KEY`: Django secret key for security

## 📄 License

This project is created for educational and portfolio purposes.

## 👨‍💻 Developer

Built with ❤️ and AI magic by Dikshageek12

---

**Make a wish, and let TripGenie create your perfect travel experience!** ✨🧞‍♂️
