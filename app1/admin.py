        
from django.contrib import admin
from .models import Person

# admin.site.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'father_name', 'mother_name','gender', 'age', 'phone_number', 'pincode', 'village', 'city', 'state', 'country','address', 'photo')
admin.site.register(Person, PersonAdmin)