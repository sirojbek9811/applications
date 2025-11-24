from rest_framework.views import APIView
from rest_framework.response import Response             
from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.permissions import IsAuthenticated

from .filters import UserFilter

from .permissions import IsAdmin
from .models import CustomUser

from users.serializers import MeSerializer, CustomUserListSerializer, CustomUserSerializer, IdFullNameSerializer


class MeView(APIView):
    """
    me view  kimligdirni qaytaradi
    """

    def get(self, request):
        user = request.user
        serializer = MeSerializer(user)
        return Response(serializer.data)


class UserListCreateView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    """
    Foydalanuvchilar ro'yxatini olish va yangi foydalanuvchi yaratish
    """

    def get(self, request):
      
        users = CustomUser.objects.filter(is_active=True)

        # qo'shimcha filterlash
        filterset = UserFilter(request.GET, queryset=users)
        if not filterset.is_valid():
            return Response(filterset.errors, status=status.HTTP_400_BAD_REQUEST)
        
        users = filterset.qs
        serializer = CustomUserListSerializer(users, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CustomUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
        
      
class UserDetailView(APIView):
    permission_classes = IsAuthenticated, [IsAdmin]
    """
    Foydalanuvchi tafsilotlarini olish, yangilash va o'chirish
    """

    def get_object(self, pk):
        try:
            return CustomUser.objects.get(pk=pk, is_active=True)
        except CustomUser.DoesNotExist:
            return None
            raise APIException("Foydalanuvchi topilmadi")

    def get(self, request, pk):
        user = self.get_object(pk)
        serializer = CustomUserSerializer(user)
        return Response(serializer.data)

    def put(self, request, pk):
        user = self.get_object(pk)
        serializer = CustomUserSerializer(instance=user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        user = self.get_object(pk)
        user.is_active = False
        user.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    


        