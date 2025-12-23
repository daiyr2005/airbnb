import os
import django
import random
from datetime import datetime, timedelta, date
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from airbnb_app_app.models import User, City, Property, Image, Booking, Review, Amenity, Rule

def clear_data():
    """Очистка всех данных"""
    print("Очистка базы данных...")
    Review.objects.all().delete()
    Booking.objects.all().delete()
    Image.objects.all().delete()
    Property.objects.all().delete()
    City.objects.all().delete()
    User.objects.all().delete()
    Amenity.objects.all().delete()
    Rule.objects.all().delete()
    print("База данных очищена")

def populate_cities():
    """Создание городов"""
    print("Создание городов...")
    cities_data = [
        'Bishkek', 'Osh', 'Almaty', 'Astana', 'Tashkent',
        'Istanbul', 'Dubai', 'Moscow', 'Tbilisi', 'Bangkok'
    ]
    cities = []
    for name in cities_data:
        city = City.objects.create(
            city_name=name,
            city_image='city_image/default.png'  # временное изображение
        )
        cities.append(city)
    print(f"Создано {len(cities)} городов")
    return cities

def populate_users():
    """Создание пользователей"""
    print("Создание пользователей...")
    roles = ['guest', 'host', 'admin']
    users = []
    for i in range(1, 11):
        user = User.objects.create(
            username=f'user{i}',
            user_name=f'User{i}',
            first_name=f'First{i}',
            last_name=f'Last{i}',
            role=random.choice(roles),
            phone_number=f'+99655500{i:03}',
            password=make_password('password123'),
            photo='user_image/default.png',  # временное изображение
            avatar='avatars/default.png'
        )
        users.append(user)
    print(f"Создано {len(users)} пользователей")
    return users

def populate_properties(cities, users):
    """Создание объектов недвижимости"""
    print("Создание объектов недвижимости...")
    property_types = ['apartment', 'house', 'studio']
    rules_list = ['no_smoking', 'pets_allowed']
    rules = [Rule.objects.create(name=r) for r in rules_list]

    properties = []
    for i in range(1, 11):
        owner = random.choice([u for u in users if u.role == 'host'])
        city = random.choice(cities)
        prop = Property.objects.create(
            title=f'Property {i}',
            description=f'Description for property {i}',
            price=Decimal(random.randint(3000, 15000)),
            city=city,
            address=f'Street {i}, Building {i}',
            property_type=random.choice(property_types),
            max_guests=random.randint(1, 6),
            bedrooms=random.randint(1, 4),
            bathrooms=random.randint(1, 3),
            owner=owner,
            is_active=True
        )
        # Добавляем случайные правила
        prop.rules.set(random.sample(rules, random.randint(1, len(rules))))
        # Создаем 3 изображения для каждой недвижимости
        for j in range(3):
            Image.objects.create(
                property=prop,
                image=f'property_images/default.png'
            )
        properties.append(prop)
    print(f"Создано {len(properties)} объектов недвижимости")
    return properties, rules

def populate_bookings(users, properties):
    """Создание бронирований"""
    print("Создание бронирований...")
    guests = [u for u in users if u.role == 'guest']
    bookings = []
    for i in range(10):
        guest = random.choice(guests)
        prop = random.choice(properties)
        check_in = date.today() + timedelta(days=random.randint(-30, 30))
        check_out = check_in + timedelta(days=random.randint(1, 7))
        booking = Booking.objects.create(
            property=prop,
            guest=guest,
            check_in=check_in,
            check_out=check_out,
            status=random.choice(['pending','approved','rejected','cancelled'])
        )
        bookings.append(booking)
    print(f"Создано {len(bookings)} бронирований")
    return bookings

def populate_reviews(users, properties):
    """Создание отзывов"""
    print("Создание отзывов...")
    guests = [u for u in users if u.role == 'guest']
    reviews = []
    for i in range(10):
        guest = random.choice(guests)
        prop = random.choice(properties)
        review = Review.objects.create(
            property=prop,
            guest=guest,
            rating=random.randint(1,5),
            comment=f'Review comment {i}',
            created_date=datetime.now()
        )
        reviews.append(review)
    print(f"Создано {len(reviews)} отзывов")
    return reviews

def populate_amenities(properties):
    """Создание удобств"""
    print("Создание удобств...")
    amenities_list = ['WiFi', 'Pool', 'Parking', 'Gym', 'Spa']
    amenities = []
    for name in amenities_list:
        amenity = Amenity.objects.create(
            name=name,
            image='amenities/default.png'
        )
        # Привязываем к случайным свойствам
        amenity.properties.set(random.sample(properties, random.randint(1, len(properties))))
        amenities.append(amenity)
    print(f"Создано {len(amenities)} удобств")
    return amenities

def main():
    print("="*80)
    print("НАЧАЛО ЗАПОЛНЕНИЯ БАЗЫ ДАННЫХ")
    print("="*80)

    clear_data()
    cities = populate_cities()
    users = populate_users()
    properties, rules = populate_properties(cities, users)
    bookings = populate_bookings(users, properties)
    reviews = populate_reviews(users, properties)
    amenities = populate_amenities(properties)

    print("="*80)
    print("БАЗА ДАННЫХ УСПЕШНО ЗАПОЛНЕНА!")
    print(f"Города: {len(cities)}, Пользователи: {len(users)}, Недвижимость: {len(properties)}, Правила: {len(rules)}, Бронирования: {len(bookings)}, Отзывы: {len(reviews)}, Удобства: {len(amenities)}")
    print("="*80)

if __name__ == '__main__':
    main()
