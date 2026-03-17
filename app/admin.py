from django.contrib import admin

from app.models import Projects, Course, Mentors

# Register your models here.
admin.site.register(Projects)
admin.site.register(Course)
admin.site.register(Mentors)