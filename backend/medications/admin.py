from django.contrib import admin
from .models import Medicine, MedicineCategory, MedicineReview, HealthCondition, MedicineAlternative

@admin.register(MedicineCategory)
class MedicineCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'created_at']

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ['name', 'strength', 'category', 'price', 'stock', 'prescription_required']
    search_fields = ['name', 'generic_name']
    list_filter = ['category', 'prescription_required', 'is_active']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(MedicineReview)
class MedicineReviewAdmin(admin.ModelAdmin):
    list_display = ['medicine', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']

@admin.register(HealthCondition)
class HealthConditionAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']
