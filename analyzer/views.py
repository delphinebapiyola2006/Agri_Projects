import json
import random
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .db_client import get_yield_data, get_unique_filters

def login_view(request):
    if request.method == 'POST':
        return redirect('dashboard')
    return render(request, 'login.html')

def dashboard_view(request):
    filters = get_unique_filters()
    return render(request, 'dashboard.html', {'filters': filters})

def map_view(request):
    filters = get_unique_filters()
    return render(request, 'map.html', {'filters': filters})

def visualizations_view(request):
    filters = get_unique_filters()
    return render(request, 'visualizations.html', {'filters': filters})

def compare_view(request):
    filters = get_unique_filters()
    return render(request, 'compare.html', {'filters': filters})

def farmer_view(request):
    filters = get_unique_filters()
    return render(request, 'farmer.html', {'filters': filters})

def about_view(request):
    return render(request, 'about.html')

def api_data(request):
    """Retrieve filtered data for charts, maps, and tables"""
    state = request.GET.get('state')
    crop = request.GET.get('crop')
    season = request.GET.get('season')
    month = request.GET.get('month')
    year = request.GET.get('year')

    filters = {}
    if state: filters['state'] = state
    if crop: filters['crop'] = crop
    if season: filters['season'] = season
    if month: filters['month'] = month
    if year: filters['year'] = year

    data = get_yield_data(filters)
    return JsonResponse(data, safe=False)

def check_crop_recommendation(request):
    """Simple dummy recommendation logic for farmer page"""
    season = request.GET.get('season', 'Kharif')
    soil = request.GET.get('soil', 'Alluvial')
    
    # Simple recommendation mapping based on season
    recommendations = {
        'Kharif': ['Rice', 'Cotton', 'Soybean', 'Sugarcane', 'Groundnut', 'Jowar', 'Bajra', 'Ragi', 'Maize'],
        'Rabi': ['Wheat', 'Barley', 'Maize', 'Jowar', 'Pulses'],
        'Zaid': ['Groundnut'],
        'Summer': ['Rice', 'Bajra'],
        'Monsoon': ['Rice', 'Soybean'],
        'Winter': ['Wheat', 'Barley'],
    }
    
    recs = recommendations.get(season, ['Wheat', 'Rice'])
    return JsonResponse({'recommended_crops': random.sample(recs, min(3, len(recs)))})
