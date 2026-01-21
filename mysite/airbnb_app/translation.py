from .models import City, Rules, Property
from modeltranslation.translator import TranslationOptions,register

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Rules)
class RulesTranslationOptions(TranslationOptions):
    fields = ('rules_name',)


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'descriptions',)