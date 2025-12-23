from django_filters import FilterSet
from .models import *

class PropertyListFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'property_type': ['exact'],
            'city': ['exact'],
            'price': [ 'gte', 'lte'],
            'bedrooms': ['gte', 'lte'],
            'bathrooms': ['gte', 'lte'],
            'is_active': ['exact'],
        }


