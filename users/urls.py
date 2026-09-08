from django.urls import path
from .views import author_profile_view

urlpatterns = [
    path('author/<str:username>/', author_profile_view, name='profile'),
]