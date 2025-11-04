from django.contrib import admin
from .models import Pet, Profile, Request, User


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
	list_display = ('id', 'pet_type', 'breed', 'status', 'location', 'created_at')
	list_filter = ('status', 'pet_type')
	search_fields = ('breed', 'location', 'description')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
	list_display = ('id', 'user', 'city')
	search_fields = ('user__username', 'city')


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
	list_display = ('id', 'reporter', 'pet', 'request_type', 'submitted_at')
	list_filter = ('request_type',)
	search_fields = ('reporter__username', 'pet__breed')


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
	list_display = ('id', 'username', 'email', 'is_staff', 'is_active')
	search_fields = ('username', 'email')


