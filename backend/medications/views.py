"""
Medications app views - Search, filter, and medicine recommendations
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Q
from django_filters import rest_framework as filters
from .models import Medicine, MedicineCategory, MedicineReview, HealthCondition
from .serializers import (
    MedicineSerializer, MedicineDetailSerializer, MedicineReviewSerializer,
    CreateReviewSerializer, HealthConditionSerializer
)


class MedicineListView(APIView):
    """List all medicines with pagination"""
    permission_classes = [AllowAny]
    
    def get(self, request):
        page = int(request.query_params.get('page', 1))
        limit = int(request.query_params.get('limit', 20))
        
        medicines = Medicine.objects.filter(is_active=True).all()
        total = medicines.count()
        
        start = (page - 1) * limit
        end = start + limit
        
        serializer = MedicineSerializer(medicines[start:end], many=True)
        return Response({
            'total': total,
            'page': page,
            'limit': limit,
            'results': serializer.data
        }, status=status.HTTP_200_OK)


class MedicineDetailView(APIView):
    """Get detailed medicine information"""
    permission_classes = [AllowAny]
    
    def get(self, request, slug):
        try:
            medicine = Medicine.objects.get(slug=slug)
            medicine.views += 1
            medicine.save()
            
            serializer = MedicineDetailSerializer(medicine)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Medicine.DoesNotExist:
            return Response(
                {'error': 'Medicine not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class SearchMedicineView(APIView):
    """Search medicines by name, generic name, or uses"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        query = request.data.get('query', '').strip()
        
        if not query or len(query) < 2:
            return Response(
                {'error': 'Search query too short'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        medicines = Medicine.objects.filter(
            Q(name__icontains=query) |
            Q(generic_name__icontains=query) |
            Q(uses__icontains=query) |
            Q(category__name__icontains=query),
            is_active=True
        ).distinct()
        
        serializer = MedicineSerializer(medicines[:20], many=True)
        return Response({
            'query': query,
            'results': serializer.data,
            'count': medicines.count()
        }, status=status.HTTP_200_OK)


class FilterMedicineView(APIView):
    """Filter medicines by category, price, rating, prescription required"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        category_id = request.data.get('category_id')
        min_price = request.data.get('min_price', 0)
        max_price = request.data.get('max_price', 100000)
        min_rating = request.data.get('min_rating', 0)
        prescription_only = request.data.get('prescription_only', False)
        
        query = Medicine.objects.filter(is_active=True)
        
        if category_id:
            query = query.filter(category_id=category_id)
        
        query = query.filter(
            price__gte=min_price,
            price__lte=max_price,
            rating__gte=min_rating
        )
        
        if prescription_only:
            query = query.filter(prescription_required=True)
        
        serializer = MedicineSerializer(query, many=True)
        return Response({
            'count': query.count(),
            'results': serializer.data
        }, status=status.HTTP_200_OK)


class HealthConditionView(APIView):
    """Get medicines recommended for specific health conditions"""
    permission_classes = [AllowAny]
    
    def get(self, request):
        conditions = HealthCondition.objects.filter(is_active=True)
        serializer = HealthConditionSerializer(conditions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        condition_id = request.data.get('condition_id')
        user_age_group = request.data.get('age_group', 'adult')
        
        try:
            condition = HealthCondition.objects.get(id=condition_id)
            
            # Get recommended medicines for this condition
            medicines = Medicine.objects.filter(
                Q(uses__icontains=condition.name) |
                Q(uses__icontains=condition.remedies),
                is_active=True
            )
            
            # Sort by dosage for user's age group
            dosage_field = f'{user_age_group}_dosage'
            medicines = [m for m in medicines if getattr(m, dosage_field)]
            
            serializer = MedicineSerializer(medicines[:10], many=True)
            return Response({
                'condition': HealthConditionSerializer(condition).data,
                'recommendations': serializer.data
            }, status=status.HTTP_200_OK)
        except HealthCondition.DoesNotExist:
            return Response(
                {'error': 'Condition not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class MedicineReviewView(APIView):
    """Create and view medicine reviews"""
    
    def get(self, request):
        medicine_id = request.query_params.get('medicine_id')
        if not medicine_id:
            return Response(
                {'error': 'medicine_id required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        reviews = MedicineReview.objects.filter(medicine_id=medicine_id)
        serializer = MedicineReviewSerializer(reviews, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        permission_classes = [IsAuthenticated]
        
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        serializer = CreateReviewSerializer(data=request.data)
        if serializer.is_valid():
            try:
                review = serializer.save(user=request.user.profile)
                return Response(
                    MedicineReviewSerializer(review).data,
                    status=status.HTTP_201_CREATED
                )
            except Exception as e:
                return Response(
                    {'error': str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
