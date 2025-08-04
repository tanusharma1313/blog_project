from django.contrib import admin

# Register your models here.
from .models import Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display=['emp_name','dept','is_active']

admin.site.register(Employee,EmployeeAdmin)