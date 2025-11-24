from rest_framework.serializers import Serializer, PrimaryKeyRelatedField
from rest_framework.fields import IntegerField, CharField, ChoiceField, DateTimeField
from .models import Application, ApplicationPerformance
from users.models import CustomUser
from users.serializers import IdFullNameSerializer


class ApplicantionPerformanceSerializer(Serializer):
    id = IntegerField()
    performer = IdFullNameSerializer()
    status = ChoiceField(choices=Application.STATUS_CHOICES)
    comment = CharField()
    created_at = DateTimeField()


class ApplicationCreateSerializer(Serializer):
    id = IntegerField(read_only=True)
    title = CharField(max_length=255)
    body = CharField()
    

    def create(self, validated_data):
        title = validated_data["title"]
        body = validated_data["body"]
        user = self.context["request"].user

        application = Application.objects.create(
            title = title,
            body = body,
            user = user
        )

        # validated_data['user'] = self.context['request'].user
        # application = Applicantion.objects.create(**validated_data)

        # application = Application.objects.create(user=user, **validated_data)
        return application


class ApplicationListSerializer(Serializer):
    id = IntegerField()
    title = CharField(max_length=255)
    status = ChoiceField(choices=Application.STATUS_CHOICES)
    user = IdFullNameSerializer()
    boss = IdFullNameSerializer()
    created_at = DateTimeField()
    updated_at = DateTimeField()


class ApplicationDetailSerializer(Serializer):
    id = IntegerField()
    title = CharField(max_length=255)
    body = CharField()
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
        application = validated_data['application']
        performers = validated_data['performers']
        user = self.context['request'].user

        application.boss = user
        application.save()

        for pr in performers:
            ApplicationPerformance.objects.create(
                application=application,
                performer=pr
            )

        return None
