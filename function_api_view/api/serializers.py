from rest_framework import serializers

from api.models import Student

class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['name' , 'roll' , 'city']
    def validate_roll(self , data) :
        if data > 200:
            raise serializers.ValidationError('seats are full now')
        return data