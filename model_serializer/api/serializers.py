from rest_framework import serializers
from .models import Student

# implementing model serializer

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['name' , 'roll' , 'city']
    def validate_roll(self , value):
        if value >= 200 :
            raise serializers.ValidationError("seats are full")
        return value
    def validate(self , data):
        candidate_name = data.get('name')
        candidate_city = data.get('city')
        if candidate_name.lower() == 'sudarshan' and candidate_city.lower()!='mtr' :
            raise serializers.ValidationError("sudarshan's city must be mtr")
        return data
