# mainapp/models/pet.py

from django.db import models

STATUS_CHOICES = [
    ('LOST', 'Lost'),
    ('FOUND', 'Found'),
    ('ADOPTED', 'Adopted'),
]

class Pet(models.Model):
    
    pet_type = models.CharField(max_length=50) 
    breed = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    
    location = models.CharField(max_length=255) 
    description = models.TextField()

    
    image = models.ImageField(upload_to='pet_images/')

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='LOST'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.pet_type} - {self.breed} ({self.status})"
    
    class Meta:
        verbose_name = "Pet"
        verbose_name_plural = "Pets"