from django.contrib import admin
from . import views

# Register your models here.

admin.site.register(views.Estudiante)
admin.site.register(views.Curso)
admin.site.register(views.Inscripción)
