from django.urls import path


from .views import ApplicationCreateListView, ApplicationDetailView


urlpatterns = [

    path('applications/', ApplicationCreateListView.as_view(), name='application-create-list'),
    path('applications/<int:pk>/', ApplicationDetailView.as_view(), name='application-detail'),
]
