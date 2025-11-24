from rest_framework.serializers import Serializer, SerializerMethodField
from rest_framework.fields import CharField, IntegerField, ChoiceField
from rest_framework.exceptions import ValidationError


from users.models import CustomUser


class CustomUserSerializer(Serializer):
    id = IntegerField(read_only=True)
    first_name = CharField(max_length=30)
    last_name = CharField(max_length=30)
    username = CharField(max_length=150)
    email = CharField(max_length=254)
    role = ChoiceField(choices=CustomUser.ROLE_CHOICES)
    phone_number = CharField(max_length=15, allow_blank=True, required=False)
    password = CharField(write_only=True, required=False)

    def create(self, validated_data):
        username = validated_data.pop('username')
        password = validated_data.pop('password', None)

        if not password:
            raise ValidationError("Password kiritish majburiy")
        
        user =  CustomUser.objects.create_user(
            username=username, 
            password=password, 
            **validated_data
            )
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)
            instance.save()
        return instance


class CustomUserListSerializer(Serializer):
    id = IntegerField(read_only=True)
    first_name = CharField(max_length=30)
    last_name = CharField(max_length=30)
    username = CharField(max_length=150)
    role = ChoiceField(choices=CustomUser.ROLE_CHOICES)


class CustomUserDetailSerializer(Serializer):
    id = IntegerField(read_only=True)
    first_name = CharField(max_length=30)
    last_name = CharField(max_length=30)
    username = CharField(max_length=150)
    email = CharField(max_length=254)
    role = ChoiceField(choices=CustomUser.ROLE_CHOICES)
    phone_number = CharField(max_length=15, allow_blank=True, required=False)


class MeSerializer(Serializer):
    id = IntegerField(read_only=True)
    full_name = SerializerMethodField(method_name='get_full_name')
    role = ChoiceField(choices=CustomUser.ROLE_CHOICES)

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    

class IdFullNameSerializer(Serializer):
    id = IntegerField(read_only=True)
    full_name = SerializerMethodField(method_name='get_full_name')

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    
    