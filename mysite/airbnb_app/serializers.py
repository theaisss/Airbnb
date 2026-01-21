from rest_framework import serializers
from .models import (UserProfile,Property,PropertyImg,Rules,Review,Booking,City)

class UserProfileListSerializer(serializers.ModelSerializer):
  class Meta:
    model = UserProfile
    fields = ['username', 'email', 'password']


class UserProfileDetailSerializer(serializers.ModelSerializer):
  class Meta:
    model = UserProfile
    fields = '__all__'

class PropertyCreateSerializer(serializers.ModelSerializer):
  class Meta:
    model = Property
    fields = '__all__'

class UserProfileNameSerializer(serializers.ModelSerializer):
  class Meta:
    model = UserProfile
    fields = ['username']

class PropertyImgSerializer(serializers.ModelSerializer):
  class Meta:
    model = PropertyImg
    fields = '__all__'

class ReviewCreateSerializer(serializers.ModelSerializer):
  class Meta:
    model = Review
    fields = '__all__'

class PropertyListSerializer(serializers.ModelSerializer):
  photo_property = PropertyImgSerializer(many=True, read_only=True)
  class Meta:
    model = Property
    fields = ['title', 'id','address', 'photo_property', 'max_guests', 'bedrooms', 'bathrooms', 'is_active', 'price']


class CitySerializer(serializers.ModelSerializer):
  city_property = PropertyListSerializer(many=True, read_only=True)
  class Meta:
    model = City
    fields = ['city_property', 'city_name']


class ReviewSerializer(serializers.ModelSerializer):
  created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%H')
  guest = UserProfileNameSerializer()
  class Meta:
    model = Review
    fields = ['guest', 'comment', 'rating', 'created_date']

class PropertyDetailSerializer(serializers.ModelSerializer):
  photo_property = PropertyImgSerializer(many=True, read_only=True)
  rules = Rules()
  city = CitySerializer()
  review_property = ReviewSerializer(many=True, read_only=True)
  get_avg_rating = serializers.SerializerMethodField()
  count_person = serializers.SerializerMethodField()
  get_price_property = serializers.SerializerMethodField()

  class Meta:
    model = Property
    fields = ['title', 'property_type', 'address', 'max_guests', 'bedrooms','city', 'bathrooms', 'is_active',
              'price', 'rules', 'photo_property',  'count_person','get_price_property',
              'get_avg_rating','review_property']

  def get_avg_rating(self, obj):
      return obj.get_avg_rating()

  def get_count_person(self, obj):
      return obj.get_count_person()

  def get_price_property(self, obj):
    return obj.get_price_property()


class RulesSerializer(serializers.ModelSerializer):
    rules_name = serializers.SerializerMethodField()

    class Meta:
     model = City
     fields = ['city_name' ,'rules_name']


    def get_rules_name(self, obj):
        return "Правила проживания стандартные"



class BookingSerializer(serializers.ModelSerializer):
  class Meta:
    model = Booking
    fields = '__all__'