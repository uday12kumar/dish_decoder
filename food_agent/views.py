from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions
from food_agent.models import SimulatedUser, FoodItem
from rest_framework import serializers
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <h1>Dish Decoder - Food Agent</h1>
    <p>Welcome to the Dish Decoder application!</p>
    <ul>
        <li><a href="/admin/">Admin Panel</a></li>
        <li><a href="/vegan-users/">Vegan Users API</a></li>
    </ul>
    """)

class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = ['name']

class SimulatedUserSerializer(serializers.ModelSerializer):
    dishes = serializers.SerializerMethodField()

    class Meta:
        model = SimulatedUser
        fields = ['username', 'dishes']

    def get_dishes(self, obj):
        return [item.name for item in obj.food_items.all()]

class VeganUsersWithDishesView(APIView):
    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        vegan_users = SimulatedUser.objects.filter(is_vegan=True).prefetch_related('food_items')
        serializer = SimulatedUserSerializer(vegan_users, many=True)
        return Response({'vegan_users': serializer.data})
