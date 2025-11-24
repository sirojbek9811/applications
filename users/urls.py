from django.urls import path


from .views import MeView, UserListCreateView, UserDetailView


urlpatterns = [

    path('me/', MeView.as_view(), name='me'),
    path('users/', UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
]   