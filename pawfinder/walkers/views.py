from django.shortcuts import render
from .models import Walker

def walker_list(request):
    walkers = Walker.objects.all()
    return render(request, 'walkers/walker_list.html', {'walkers': walkers})