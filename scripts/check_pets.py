import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','myproject.settings')
import django
django.setup()
from mainapp.models.pet import Pet
print('Pets in DB:', Pet.objects.count())
for p in Pet.objects.all()[:12]:
    print(p.id, p.pet_type, p.breed, p.status)
