from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r'estudiantes', views.EstudianteViewSet, basename='estudiante')
router.register(r'cursos', views.CursoViewSet, basename='curso')
router.register(r'inscripciones', views.InscripciónViewSet, basename='inscripcion')

urlpatterns = [
    path('', include(router.urls)),
]
