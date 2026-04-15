from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('map/', views.map_view, name='map_view'),
    path('visualizations/', views.visualizations_view, name='visualizations'),
    path('compare/', views.compare_view, name='compare'),
    path('farmer/', views.farmer_view, name='farmer'),
    path('about/', views.about_view, name='about'),
    path('api/data/', views.api_data, name='api_data'),
    path('api/recommend/', views.check_crop_recommendation, name='api_recommend'),
]
