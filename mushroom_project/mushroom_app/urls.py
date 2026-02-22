from django.urls import path
from .views import MushroomPredict

urlpatterns = [
    path('predict/', MushroomPredict.as_view(), name='mushroom_predict')
]