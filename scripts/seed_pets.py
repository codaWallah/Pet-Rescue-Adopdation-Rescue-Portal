"""Seed the database with sample Pet records.
Run from project root:
    python scripts/seed_pets.py
"""
import os
import sys
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
# Ensure project root is on sys.path so `import myproject` works when run as a script
sys.path.append(os.getcwd())
# Initialize Django
django.setup()

from mainapp.models.pet import Pet
from django.utils import timezone

SAMPLES = [
    {
        'pet_type': 'Dog', 'breed': 'Labrador Retriever', 'color': 'Yellow',
        'location': 'Downtown Park', 'description': 'Friendly lab, medium size, very playful.', 'status': 'LOST'
    },
    {
        'pet_type': 'Cat', 'breed': 'Siamese', 'color': 'Seal Point',
        'location': 'Northside Apartments', 'description': 'Blue eyes, shy but responds to food.', 'status': 'FOUND'
    },
    {
        'pet_type': 'Dog', 'breed': 'German Shepherd', 'color': 'Black/Tan',
        'location': 'Riverside', 'description': 'Large, wearing a red collar.', 'status': 'LOST'
    },
    {
        'pet_type': 'Rabbit', 'breed': 'Dutch', 'color': 'White/Brown',
        'location': 'Community Garden', 'description': 'Small rabbit, gentle, no tag.', 'status': 'FOUND'
    },
    {
        'pet_type': 'Cat', 'breed': 'Domestic Shorthair', 'color': 'Tabby',
        'location': 'Main Street', 'description': 'Very vocal tabby, microchipped maybe.', 'status': 'ADOPTED'
    },
    {
        'pet_type': 'Dog', 'breed': 'Beagle', 'color': 'Tri-color',
        'location': 'Lakeview', 'description': 'Curious beagle, loves to follow scents.', 'status': 'FOUND'
    },
    {
        'pet_type': 'Bird', 'breed': 'Cockatiel', 'color': 'Grey/Yellow',
        'location': 'Sunset Terrace', 'description': 'Tame cockatiel, whistles tunes.', 'status': 'LOST'
    },
    {
        'pet_type': 'Dog', 'breed': 'Poodle', 'color': 'White',
        'location': 'Elmwood', 'description': 'Small poodle, groomed recently.', 'status': 'ADOPTED'
    },
    {
        'pet_type': 'Cat', 'breed': 'Maine Coon', 'color': 'Brown',
        'location': 'Harbor', 'description': 'Large fluffy cat, friendly with people.', 'status': 'FOUND'
    },
    {
        'pet_type': 'Dog', 'breed': 'Bulldog', 'color': 'Brindle',
        'location': 'Warehouse District', 'description': 'Stocky bulldog, calm and slow.', 'status': 'LOST'
    },
    {
        'pet_type': 'Cat', 'breed': 'Persian', 'color': 'White',
        'location': 'Hillcrest', 'description': 'Long-haired Persian, needs grooming.', 'status': 'FOUND'
    },
    {
        'pet_type': 'Dog', 'breed': 'Mixed Breed', 'color': 'Black',
        'location': 'Old Town', 'description': 'Young mix, very energetic.', 'status': 'ADOPTED'
    },
]

created = 0
for sample in SAMPLES:
    # Use get_or_create to avoid duplicates on repeated runs
    pet, created_flag = Pet.objects.get_or_create(
        pet_type=sample['pet_type'],
        breed=sample['breed'],
        color=sample['color'],
        location=sample['location'],
        defaults={
            'description': sample['description'],
            # ImageField: point to placeholder in media/pet_images so UI shows image
            'image': 'pet_images/placeholder.svg',
            'status': sample['status'],
            'created_at': timezone.now(),
            'updated_at': timezone.now(),
        }
    )
    if created_flag:
        created += 1
        print(f"Created: {pet}")
    else:
        # If the pet already existed but has no image path, set the placeholder
        if not pet.image:
            pet.image = 'pet_images/corgis.jpg'
            pet.updated_at = timezone.now()
            pet.save()
            print(f"Updated (image set): {pet}")
        else:
            print(f"Exists: {pet}")

print(f"Done. {created} new pets created.")
