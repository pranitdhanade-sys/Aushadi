"""
Medications app URLs
"""
from django.urls import path
from .views import (
    MedicineListView, MedicineDetailView, SearchMedicineView,
    FilterMedicineView, HealthConditionView, MedicineReviewView
)

app_name = 'medications'

urlpatterns = [
    path('list/', MedicineListView.as_view(), name='medicine_list'),
    path('detail/<slug:slug>/', MedicineDetailView.as_view(), name='medicine_detail'),
    path('search/', SearchMedicineView.as_view(), name='search_medicine'),
    path('filter/', FilterMedicineView.as_view(), name='filter_medicine'),
    path('health-conditions/', HealthConditionView.as_view(), name='health_conditions'),
    path('review/', MedicineReviewView.as_view(), name='create_review'),
]
