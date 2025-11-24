from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.permissions import IsAuthenticated


from .models import Application, ApplicationPerformance
from users.models import CustomUser
from .serializers import ApplicationCreateSerializer, ApplicationListSerializer, ApplicationDetailSerializer, AttachmentAppSerializer
from .filters import ApplicationFilter


class ApplicationCreateListView(APIView):
    permission_classes = [IsAuthenticated]

    
    def post(self, request):
        user = request.user
        if user.role != CustomUser.ROLE_USER:
            raise APIException("Faqat oddiy foydalanuvchilar ariza yaratishi mumkin.")
        
        serializer = ApplicationCreateSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):

        user = request.user
        print(user.role)
        if user.role == CustomUser.ROLE_USER:
            applications = Application.objects.filter(user=user)
        elif user.role == CustomUser.ROLE_PERFORMER:
            applications = Application.objects.filter(performances__performer=user)
        else:
            applications = Application.objects.all()

        #filtrlash
        filterset = ApplicationFilter(request.GET, queryset=applications)
        if not filterset.is_valid():
            return Response(filterset.errors, status=status.HTTP_400_BAD_REQUEST)
        applications = filterset.qs

        serializer = ApplicationListSerializer(applications, many=True)
        return Response(serializer.data)
    

class ApplicationDetailView(APIView):
    permission_classes = [IsAuthenticated]

    """
    Ariza tafsilotlarini olish, yangilash va o'chirish
    """

    def get_object(self, pk):
        try:
            return Application.objects.get(pk=pk)
        except Application.DoesNotExist:
            raise APIException("Ariza topilmadi.")

    def get(self, request, pk):
        application = self.get_object(pk)

        user= request.user
        if user.role == CustomUser.ROLE_BOSS and application.status == Application.new:
            application.status = Application.progress
            application.save()
        elif user.role == CustomUser.ROLE_PERFORMER and application.status == Application.progress:
            app_performances = ApplicationPerformance.objects.filter(application=application, performer=user).first()
            app_performances.status = Application.progress
            app_performances.save()
        
        serializer = ApplicationDetailSerializer(application)
        return Response(serializer.data)


class AttachmentApplicationView(APIView):
    permission_classes = [IsAuthenticated]

    """
    Arizaga ijrochi biriktirish
    """

    def post(self, request):
        user = request.user
        if user.role != CustomUser.ROLE_BOSS:
            raise APIException("Faqat boshliq arizaga fayl biriktirishi mumkin.")
        serializer = AttachmentAppSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ApplicationDoneView(APIView):
    permission_classes = [IsAuthenticated]

    """
    Arizaga ijrochi biriktirish
    """

    def get_object(self, pk):
        try:
            return Application.objects.get(pk=pk)
        except Application.DoesNotExist:
            raise APIException("Ariza topilmadi.")
        


    def post(self, request, pk):
        app = self.get_object(pk)
        user = request.user
        if user.role != CustomUser.ROLE_BOSS:
            raise APIException("Faqat boshliq arizaga fayl biriktirishi mumkin.")
        elif app.status != Application.progress:
            raise APIException("Xatolik")
        
        app_performances = app.performances.all()
        for app_per in app_performances:
            if app_per.status != Application.done:
                raise APIException("Xatolik")

        
        app.status = Application.done
        app.save()

        return Response(status=status.HTTP_200_OK)
    

class ApplicationRejectView(APIView):
    permission_classes = [IsAuthenticated]

    """
    Arizaga ijrochi biriktirish
    """

    def get_object(self, pk):
        try:
            return Application.objects.get(pk=pk)
        except Application.DoesNotExist:
            raise APIException("Ariza topilmadi.")
        


    def post(self, request, pk):
        app = self.get_object(pk)
        user = request.user
        if user.role != CustomUser.ROLE_BOSS:
            raise APIException("Faqat boshliq arizaga fayl biriktirishi mumkin.")
        elif app.status != Application.progress:
            raise APIException("Xatolik")
        
        app_performances = app.performances.all()
        for app_per in app_performances:
            if app_per.status != Application.done:
                raise APIException("Xatolik")

        
        app.status = Application.progress
        app.save()

        for app_per in app_performances:
            app_per.status = Application.new
            app.save()

        return Response(status=status.HTTP_200_OK)
