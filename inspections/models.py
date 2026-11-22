from django.db import models
from django.contrib.auth.models import User
from products.models import Product
from inspections.validators import validate_inspection_image


class Inspection(models.Model):

    PREDICTION_CHOICES = [
        ('NORMAL', 'Normal'),
        ('DEFECTIVE', 'Defective'),
        ('PENDING', 'Pending'),
        ('FAILED', 'Failed'),
    ]

    REVIEW_CHOICES = [
        ('PENDING', 'Pending Review'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='inspections'
    )

    inspector = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='inspections'
    )

    # Retained for compatibility with existing inspection records.
    image = models.ImageField(
        upload_to='inspections/',
        validators=[validate_inspection_image],
        blank=True,
        null=True
    )

    predicted_class = models.CharField(
        max_length=20,
        choices=PREDICTION_CHOICES,
        default='PENDING'
    )

    confidence = models.FloatField(null=True, blank=True)

    defect_probability = models.FloatField(null=True, blank=True)

    model_version = models.CharField(max_length=50, blank=True)

    review_status = models.CharField(
        max_length=20,
        choices=REVIEW_CHOICES,
        default='PENDING'
    )

    review_comment = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Inspection #{self.id} - {self.predicted_class}"


class InspectionImage(models.Model):

    inspection = models.ForeignKey(
        Inspection,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='inspections/',
        validators=[validate_inspection_image]
    )

    predicted_class = models.CharField(
        max_length=20,
        choices=Inspection.PREDICTION_CHOICES,
        default='PENDING'
    )

    confidence = models.FloatField(null=True, blank=True)

    defect_probability = models.FloatField(null=True, blank=True)

    model_version = models.CharField(max_length=50, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image #{self.id} - Inspection #{self.inspection_id}"