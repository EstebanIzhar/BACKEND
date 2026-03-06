from django.urls import path
from . import views

urlpatterns =[
    path('citas/', views.citas),
    path('api/citas/<int:id>/', views.cita_detalle),
]

