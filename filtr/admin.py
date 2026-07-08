from django.contrib import admin
from .models import Filter

@admin.register(Filter)
class FilterAdmin(admin.ModelAdmin):
    list_display = ('name','price','category')
    search_fields = ['name','category']
    list_filter = ('category',)