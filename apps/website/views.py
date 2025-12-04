from django.shortcuts import render
from .models import HeroSection
# Create your views here.


def load_website(request):
    hero = HeroSection.objects.get(is_active = True)
    context={
        'hero':hero,
    }
    return render(request, 'main.html', context)