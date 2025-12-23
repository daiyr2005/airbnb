

from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework import serializers


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('first_name', 'username','age',  'password',  'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }






class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','photo','first_name', 'last_name', 'user_role']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'user_role']



class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ['image']

class ReviewdSerializer(serializers.ModelSerializer):
    guest = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ['rating']

class PropertyListSerializer(serializers.ModelSerializer):
    review = ReviewdSerializer(many=True, read_only=True)
    city = CitySerializer(many=True, read_only=True)
    images = PropertyImageSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
             'city', 'property_type','address', 'rules', ' price', 'images', 'review', 'avg_rating', 'count_people' ]

        def get_avg_rating(self, obj):  # ✔️ метод на уровне сериализатора
            return obj.get_avg_rating()

        def get_count_people(self, obj):
            return obj.get_count_people()


class ReviewSerializer(serializers.ModelSerializer):
    guest = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = [ 'guest', 'rating', 'comment', 'created_at']

class PropertyDetailSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    city = CitySerializer(many=True, read_only=True)
    review = ReviewSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            'id', 'title', 'description', 'price', 'city',
            'address', 'property_type', 'rules', 'max_guests', 'bedrooms',
            'bathrooms', 'owner', 'images', 'amenities', 'is_active', 'count_people', 'avg_rating'
        ]

        def get_avg_rating(self, obj):
            return obj.get_avg_rating()

        def get_count_people(self, obj):
            return obj.get_count_people()




class BookingSerializer(serializers.ModelSerializer):
    guest = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'property', 'guest', 'check_in', 'check_out', 'status', 'created_at']
