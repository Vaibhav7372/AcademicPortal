from django.contrib import admin
from .models import Student, HomeSlider

admin.site.register(Student)
admin.site.site_header = 'Acadamic Portal Admin'

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll', 'age', 'city')
    search_fields = ('name', 'roll')
    list_filter = ('age', 'city')
    

@admin.register(HomeSlider)
class HomeSliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at')
    list_filter = ('is_active',)