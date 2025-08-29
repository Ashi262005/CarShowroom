import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Car_Showroom.settings')
django.setup()

from Car.models import Car

# Sample car data
cars_data = [
    {
        'name': 'Camry',
        'brand': 'Toyota',
        'model': 'LE',
        'year': 2023,
        'price': 25000.00,
        'description': 'Reliable and fuel-efficient sedan with advanced safety features.',
        'is_available': True
    },
    {
        'name': 'Accord',
        'brand': 'Honda',
        'model': 'Sport',
        'year': 2023,
        'price': 28000.00,
        'description': 'Sporty sedan with excellent performance and comfort.',
        'is_available': True
    },
    {
        'name': 'Model 3',
        'brand': 'Other',
        'model': 'Standard Range',
        'year': 2023,
        'price': 35000.00,
        'description': 'Electric vehicle with autopilot and premium interior.',
        'is_available': True
    },
    {
        'name': 'X5',
        'brand': 'BMW',
        'model': 'xDrive40i',
        'year': 2023,
        'price': 60000.00,
        'description': 'Luxury SUV with advanced technology and performance.',
        'is_available': True
    },
    {
        'name': 'C-Class',
        'brand': 'Mercedes-Benz',
        'model': 'C300',
        'year': 2023,
        'price': 45000.00,
        'description': 'Elegant luxury sedan with premium features.',
        'is_available': True
    }
]

# Create cars
for car_data in cars_data:
    car, created = Car.objects.get_or_create(
        name=car_data['name'],
        brand=car_data['brand'],
        defaults=car_data
    )
    if created:
        print(f"Created: {car.brand} {car.name}")
    else:
        print(f"Already exists: {car.brand} {car.name}")

print("Sample cars added successfully!")