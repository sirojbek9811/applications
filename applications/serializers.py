from rest_framework.serializers import Serializer
from rest_framework.fields import CharField, ChoiceField, DateTimeField, PrimaryKeyRelatedField, TextField, IntergerField

from .models import Application, ApplicationPerformance
from users.models import CustomUser
from users.serializers import IdFullNameSerializer


class ApplicantionPerformanceSerializer(Serializer):
    id = IntergerField()
    performer = IdFullNameSerializer()
    status = ChoiceField(choices=Application.STATUS_CHOICES)
    comment = TextField()
    created_at = DateTimeField()


class ApplicationCreateSerializer(Serializer):
    title = CharField(max_length=255)
    body = TextField()


class ApplicationListSerializer(Serializer):
    id = IntergerField()
    title = CharField(max_length=255)
    status = ChoiceField(choices=Application.STATUS_CHOICES)
    user = IdFullNameSerializer()
    boss = IdFullNameSerializer()
    created_at = DateTimeField()
    updated_at = DateTimeField()


class ApplicationDetailSerializer(Serializer):
    id = IntergerField()
    title = CharField(max_length=255)
    body = TextField()
    status = ChoiceField(choices=Application.STATUS_CHOICES)
    user = IdFullNameSerializer()
    boss = IdFullNameSerializer()
    created_at = DateTimeField()
    updated_at = DateTimeField()
    performances = ApplicantionPerformanceSerializer(many=True)


class AttachmentAppSerializer(Serializer):
    application = PrimaryKeyRelatedField(queryset=Application.objects.filter(status=Application.progress))
    performers = PrimaryKeyRelatedField(queryset=CustomUser.objects.filter(role=CustomUser.ROLE_PERFORMER), many=True)
    
    def create(self, validated_data):
        pass
    

