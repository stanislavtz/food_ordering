
from django.urls import path
from . import views

urlpatterns = [
    path('', views.MenuList.as_view(), name='home'),
    path('item/<int:pk>', views.ItemDetails.as_view(), name='details'),
    path('about', views.AboutView.as_view(), name='about'),
]
