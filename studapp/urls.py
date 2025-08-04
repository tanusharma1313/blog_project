from django.urls import path 
from studapp.views import StudentView

urlpatterns = [
    path('api',StudentView.as_view()),
    path('api/<id>',StudentView.as_view()),
]