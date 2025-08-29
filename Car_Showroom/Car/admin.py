from django.contrib import admin
from .models import Car, Inquiry

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'model', 'year', 'price', 'is_available']
    list_filter = ['brand', 'year', 'is_available']
    search_fields = ['name', 'brand', 'model']
    list_editable = ['is_available']

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'car', 'email', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    readonly_fields = ['created_at']