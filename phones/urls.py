from os import name

from django.urls import path
from .views import *

urlpatterns = [
    path('', all_phones, name='main_phones'),
    path('detail/<int:id>/', detail_phone, name='detail'),
    path('update/<int:id>/', UpdatePhone.as_view(), name='update'),
    path('add_phone/', CreatePhone.as_view(), name='add_phone'),
    path('delete/<int:id>', delete_phone, name='delete'),
    path('add_platform/', CreatePlatform.as_view(), name='add_platform'),
]
