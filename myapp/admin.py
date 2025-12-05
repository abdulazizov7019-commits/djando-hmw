from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import IshlabChiqaruvchi, Avtomobil, Sotuvchi

admin.site.register(IshlabChiqaruvchi)
admin.site.register(Avtomobil)
admin.site.register(Sotuvchi)