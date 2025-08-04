from django.contrib import admin

from .models import CustomUser, FoodItem, SimulatedConversation , SimulatedUser
@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'is_staff', 'is_active')
    search_fields = ('email', 'first_name', 'last_name')
    list_filter = ('is_staff', 'is_active')

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_vegan', 'created_at', 'updated_at')
    search_fields = ('name', 'ingredients')
    list_filter = ('is_vegan', 'created_at')
    ordering = ('-created_at',)

@admin.register(SimulatedUser)
class SimulatedUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'is_vegan', 'created_at', 'updated_at')
    list_filter = ('is_vegan', 'created_at')
    ordering = ('-created_at',)

@admin.register(SimulatedConversation)
class SimulatedConversationAdmin(admin.ModelAdmin):
    list_display = ('simulated_user', 'conversation', 'created_at')
    list_filter = ('created_at',)
    ordering = ('-created_at',)