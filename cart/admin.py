from django.contrib import admin
from .models import Order, OrderItem

# --- CUSTOMIZE ADMIN INTERFACE ---
admin.site.site_header = "TECH HIVE | Control Center"
admin.site.site_title = "Tech Hive Admin Portal"
admin.site.index_title = "Welcome to the Hive Management"

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'price', 'quantity']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # This makes the list look very clean and professional
    list_display = ['id', 'user', 'full_name', 'total_price', 'status', 'created']
    list_filter = ['status', 'created']
    list_editable = ['status'] # Allows quick confirm/decline
    search_fields = ['id', 'full_name', 'user__email']
    inlines = [OrderItemInline]
    
    # Custom CSS to make the status badges look like your UI
    class Media:
        css = {
            'all': ('admin/css/custom_admin.css',)
        }