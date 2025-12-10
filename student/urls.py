from django.urls import path
from .views import activateuserview, deluserview, getuserview, registeruserview, loginuserview,deactivateuserview

urlpatterns = [
    path('register/', registeruserview.as_view(), name='register'),
    path('login/', loginuserview.as_view(), name='login'),
    path('getdata/<int:user_id>/', getuserview.as_view(), name='getdata'),
    path('deletedata/<int:user_id>/', deluserview.as_view(), name='deletedata'),
    path('deactivate/<int:user_id>/', deactivateuserview.as_view(), name='deactivate'),
    path('activate/<int:user_id>/', activateuserview.as_view(), name='activate'),
]
