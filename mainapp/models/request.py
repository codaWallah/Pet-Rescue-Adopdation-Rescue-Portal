# mainapp/models/request.py

from django.db import models
from django.conf import settings 
from .pet import Pet 

REQUEST_TYPE_CHOICES = [
    ('LOST', 'Lost Report'),
    ('FOUND', 'Found Report'),
    ('CLAIM', 'Claim Report'),
]

class Request(models.Model):
    
    
    
    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='pet_reports'
    )

    
    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='requests'
    )

    request_type = models.CharField(
        max_length=10, 
        choices=REQUEST_TYPE_CHOICES
    )

    details = models.TextField(
        blank=True, 
        null=True, 
        help_text="Additional details specific to this request."
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request for {self.pet.breed} by {self.reporter.username} ({self.request_type})"

    class Meta:
        verbose_name = "Request"
        verbose_name_plural = "Requests"