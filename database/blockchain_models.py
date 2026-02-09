"""
Database models for blockchain integration (future enhancement)
"""
from django.db import models
from orders.models import Order


class BlockchainTransaction(models.Model):
    """Record transactions on blockchain for transparency"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='blockchain_records')
    transaction_hash = models.CharField(max_length=255, unique=True)
    block_number = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)  # pending, confirmed, failed
    medicine_details = models.JSONField()
    seller_address = models.CharField(max_length=255)
    buyer_address = models.CharField(max_length=255)
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"Blockchain Record - {self.order.order_id}"


class SupplyChainRecord(models.Model):
    """Track medicine supply chain on blockchain"""
    medicine = models.ForeignKey('medications.Medicine', on_delete=models.CASCADE)
    batch_number = models.CharField(max_length=100)
    manufacturer_hash = models.CharField(max_length=255)
    distributor_hash = models.CharField(max_length=255)
    retailer_hash = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=255)
    temperature = models.FloatField(null=True, blank=True)
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"Supply Chain - {self.medicine.name} ({self.batch_number})"
