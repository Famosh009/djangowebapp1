from django.urls import path
from .views import homeView, add, addrecord, update, updaterecord, delete

urlpatterns = [
    path('', homeView, name='home'),
    path('add/', add, name='add'),
    path('addrecord/', addrecord, name='addrecord'),
    path('update/<int:id>', update, name='update'),
    path('updaterecord/<int:id>', updaterecord, name='updaterecord'),
    path('delete/<int:id>', delete, name='delete'),
]