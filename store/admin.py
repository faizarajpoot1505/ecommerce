from django.contrib import admin
from .models import Category, Product, Order, OrderItem

# Register your models here.
admin.site.register(Category)
admin.site.register(Product)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'phone', 'total_price', 'created_at')
    inlines = [OrderItemInline]

    

