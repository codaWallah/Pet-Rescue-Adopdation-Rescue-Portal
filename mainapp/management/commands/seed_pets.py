from django.core.management.base import BaseCommand
from django.utils import timezone

from mainapp.models.pet import Pet

SAMPLES = [
    {'pet_type': 'Dog', 'breed': 'Labrador Retriever', 'color': 'Yellow', 'location': 'Downtown Park', 'description': 'Hair: short yellow; Nature: friendly and playful; Look: medium-sized lab with a blue collar.', 'status': 'LOST'},
    {'pet_type': 'Cat', 'breed': 'Siamese', 'color': 'Seal Point', 'location': 'Northside Apartments', 'description': 'Blue eyes, shy but responds to food.', 'status': 'FOUND'},
    {'pet_type': 'Dog', 'breed': 'German Shepherd', 'color': 'Black/Tan', 'location': 'Riverside', 'description': 'Hair: dense black/tan; Nature: alert and loyal; Look: large shepherd with a thin red collar.', 'status': 'LOST'},
    {'pet_type': 'Rabbit', 'breed': 'Dutch', 'color': 'White/Brown', 'location': 'Community Garden', 'description': 'Hair: short; Nature: gentle; Look: white/brown Dutch rabbit with a small pink nose.', 'status': 'FOUND'},
    {'pet_type': 'Cat', 'breed': 'Domestic Shorthair', 'color': 'Tabby', 'location': 'Main Street', 'description': 'Hair: short tabby stripes; Nature: vocal and clingy; Look: medium tabby with green eyes.', 'status': 'ADOPTED'},
    {'pet_type': 'Dog', 'breed': 'Beagle', 'color': 'Tri-color', 'location': 'Lakeview', 'description': 'Hair: short tri-color; Nature: curious; Look: small beagle with white-tipped tail.', 'status': 'FOUND'},
    {'pet_type': 'Bird', 'breed': 'Cockatiel', 'color': 'Grey/Yellow', 'location': 'Sunset Terrace', 'description': 'Hair: (feathers) grey with yellow crest; Nature: social; Look: small cockatiel with a yellow crest.', 'status': 'LOST'},
    {'pet_type': 'Dog', 'breed': 'Poodle', 'color': 'White', 'location': 'Elmwood', 'description': 'Hair: curly white coat; Nature: energetic and smart; Look: small white poodle with clipped fur.', 'status': 'ADOPTED'},
    {'pet_type': 'Cat', 'breed': 'Maine Coon', 'color': 'Brown', 'location': 'Harbor', 'description': 'Hair: long brown mane; Nature: friendly giant; Look: very fluffy large cat.', 'status': 'FOUND'},
    {'pet_type': 'Dog', 'breed': 'Bulldog', 'color': 'Brindle', 'location': 'Warehouse District', 'description': 'Hair: short brindle; Nature: calm and stubborn; Look: stocky bulldog with wrinkled face.', 'status': 'LOST'},
    {'pet_type': 'Cat', 'breed': 'Persian', 'color': 'White', 'location': 'Hillcrest', 'description': 'Hair: long white; Nature: docile; Look: flat-faced Persian that likes to be pampered.', 'status': 'FOUND'},
    {'pet_type': 'Dog', 'breed': 'Mixed Breed', 'color': 'Black', 'location': 'Old Town', 'description': 'Hair: short black; Nature: playful; Look: young black mix, medium sized with bright eyes.', 'status': 'ADOPTED'},
    # Extra samples to reach 15
    {'pet_type': 'Cat', 'breed': 'Ragdoll', 'color': 'Seal', 'location': 'Maple Street', 'description': 'Hair: semi-long seal point; Nature: very relaxed and cuddly; Look: blue eyes and a fluffy tail.', 'status': 'FOUND'},
    {'pet_type': 'Dog', 'breed': 'Corgi', 'color': 'Fawn', 'location': 'Oakwood', 'description': 'Hair: short fawn; Nature: energetic and friendly; Look: short-legged corgi with big ears.', 'status': 'ADOPTED'},
    {'pet_type': 'Dog', 'breed': 'Siberian Husky', 'color': 'Grey/White', 'location': 'Pinecrest', 'description': 'Hair: thick double coat grey/white; Nature: energetic and vocal; Look: striking blue eyes and wolf-like markings.', 'status': 'FOUND'},
]

class Command(BaseCommand):
    help = 'Seed the database with sample pets (15 entries)'

    def handle(self, *args, **options):
        created = 0
        for sample in SAMPLES:
            pet, created_flag = Pet.objects.get_or_create(
                pet_type=sample['pet_type'],
                breed=sample['breed'],
                color=sample['color'],
                location=sample['location'],
                defaults={
                    'description': sample['description'],
                    'image': '',
                    'status': sample['status'],
                    'created_at': timezone.now(),
                    'updated_at': timezone.now(),
                }
            )
            if created_flag:
                created += 1
                self.stdout.write(self.style.SUCCESS(f'Created: {pet}'))
            else:
                self.stdout.write(f'Exists: {pet}')

        self.stdout.write(self.style.SUCCESS(f'Done. {created} new pets created.'))
