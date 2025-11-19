from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('get-response/', views.get_chatbot_response, name='get_response'),
]
