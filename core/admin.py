from django.contrib import admin
from .models import TeacherInformation, TeacherProfile

# Register your models here.
admin.site.register(TeacherInformation)
admin.site.register(TeacherProfile)