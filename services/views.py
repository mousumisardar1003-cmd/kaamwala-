from django.shortcuts import render
from worker.models import Worker


# ✅ ADD THIS (MISSING)
def home(request):
    return render(request, 'index.html')


# ✅ YOUR EXISTING SEARCH (KEEP IT)
def search(request):
    service = request.GET.get('service', '')
    location = request.GET.get('location', '')

    workers = Worker.objects.all()

    if service:
        workers = workers.filter(service__icontains=service)

    if location:
        workers = workers.filter(location__icontains=location)

    return render(request, 'search_results.html', {
        'workers': workers
    })

def services_page(request):
    return render(request, 'services_page.html')

def how_it_works(request):
    return render(request, 'how_it_works.html')

def firebase_login(request):
    return render(request, 'firebase_login.html')