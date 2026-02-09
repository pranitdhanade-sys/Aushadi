"""
Medications app models - Medicine catalog and management
"""
from django.db import models
from django.core.validators import MinValueValidator
from datetime import datetime


class MedicineCategory(models.Model):
    """Categories of medicines"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    icon = models.ImageField(upload_to='categories/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Medicine Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class HealthCondition(models.Model):
    """Health conditions for health-aware recommendations"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    symptoms = models.TextField(help_text="Comma-separated symptoms")
    remedies = models.TextField()
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name


class Medicine(models.Model):
    """Medicine/Drug details with age-wise concentrations"""
    
    STRENGTH_CHOICES = [
        ('500mg', '500mg'),
        ('250mg', '250mg'),
        ('100mg', '100mg'),
        ('50mg', '50mg'),
        ('10mg', '10mg'),
        ('5mg', '5mg'),
        ('1mg', '1mg'),
        ('0.5mg', '0.5mg'),
    ]
    
    name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200)
    category = models.ForeignKey(MedicineCategory, on_delete=models.CASCADE, related_name='medicines')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = models.FloatField(default=0, validators=[MinValueValidator(0)])
    stock = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    manufacturer = models.CharField(max_length=200)
    strength = models.CharField(max_length=20, choices=STRENGTH_CHOICES)
    form = models.CharField(max_length=50, help_text="e.g., Tablet, Capsule, Syrup")
    unit = models.CharField(max_length=20, help_text="e.g., Strip of 10, Bottle 100ml")
    
    # Medical information
    uses = models.TextField()
    side_effects = models.TextField()
    contraindications = models.TextField()
    prescription_required = models.BooleanField(default=False)
    
    # Age-wise concentrations
    child_dosage = models.CharField(max_length=100, blank=True)
    teen_dosage = models.CharField(max_length=100, blank=True)
    adult_dosage = models.CharField(max_length=100, blank=True)
    senior_dosage = models.CharField(max_length=100, blank=True)
    
    # Product details
    expiry_date = models.DateField()
    batch_number = models.CharField(max_length=50)
    image = models.ImageField(upload_to='medicines/')
    
    # SEO and tracking
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)
    rating = models.FloatField(default=0, validators=[MinValueValidator(0)])
    views = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['name', 'is_active']),
            models.Index(fields=['category', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.strength}"
    
    @property
    def discounted_price(self):
        return self.price * (1 - self.discount_percentage / 100)


class MedicineReview(models.Model):
    """Customer reviews for medicines"""
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey('users.UserProfile', on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MinValueValidator(5)])
    title = models.CharField(max_length=200)
    review_text = models.TextField()
    helpful_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('medicine', 'user')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Review for {self.medicine} by {self.user}"


class MedicineAlternative(models.Model):
    """Alternative medicines for substitution"""
    original_medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='alternatives')
    alternative_medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='alternative_to')
    reason = models.TextField(help_text="Why this is an alternative")
    
    class Meta:
        unique_together = ('original_medicine', 'alternative_medicine')
    
    def __str__(self):
        return f"{self.original_medicine} <-> {self.alternative_medicine}"
