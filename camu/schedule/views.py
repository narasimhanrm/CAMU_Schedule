from django.shortcuts import render


def home(request):
    """Render the CAMU schedule page."""
    return render(request, 'schedule.html')
