"""
Medications app serializers
"""
from rest_framework import serializers
from .models import Medicine, MedicineCategory, MedicineReview, HealthCondition


class MedicineCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicineCategory
        fields = ['id', 'name', 'description', 'icon']


class MedicineSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    discounted_price = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    
    class Meta:
        model = Medicine
        fields = [
            'id', 'name', 'generic_name', 'category', 'category_name', 'description',
            'price', 'discounted_price', 'discount_percentage', 'stock', 'manufacturer',
            'strength', 'form', 'unit', 'uses', 'side_effects', 'prescription_required',
            'child_dosage', 'teen_dosage', 'adult_dosage', 'senior_dosage',
            'expiry_date', 'image', 'rating', 'slug'
        ]


class MedicineDetailSerializer(serializers.ModelSerializer):
    category = MedicineCategorySerializer(read_only=True)
    reviews = serializers.SerializerMethodField()
    
    class Meta:
        model = Medicine
        fields = '__all__'
    
    def get_reviews(self, obj):
        reviews = obj.reviews.all()[:5]
        return MedicineReviewSerializer(reviews, many=True).data


class MedicineReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.user.username', read_only=True)
    
    class Meta:
        model = MedicineReview
        fields = ['id', 'user_name', 'rating', 'title', 'review_text', 'helpful_count', 'created_at']


class CreateReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicineReview
        fields = ['medicine', 'rating', 'title', 'review_text']


class HealthConditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthCondition
        fields = ['id', 'name', 'description', 'symptoms', 'remedies']
