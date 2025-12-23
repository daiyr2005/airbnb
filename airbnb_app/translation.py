from modeltranslation.translator import register, TranslationOptions
from .models import *


@register(User)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('first_name', 'last_name')


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Property)
class HotelTranslationOptions(TranslationOptions):
    fields = ('title','description')


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)


@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(Rule)
class RoleTranslationOptions(TranslationOptions):
    fields = ('name',)
