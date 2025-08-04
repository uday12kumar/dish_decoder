from django.urls import path
from .views import VeganUsersWithDishesView, home



urlpatterns = [
    path('', home, name='home'),
    path('vegan-users/', VeganUsersWithDishesView.as_view(), name='vegan_users_with_dishes'),
]