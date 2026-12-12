from rest_framework import serializers

from users.models import UserModel


class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=20)
    age = serializers.IntegerField()
    status = serializers.BooleanField()
    weight = serializers.FloatField

    def create(self, validated_data:dict):
        user = UserModel.object.create(**validated_data)
        return user

    def update(self, instance,validate_data:dict):
        for key, value in validate_data.items():
            setattr(instance,key,value)
        instance.save()
        return instance