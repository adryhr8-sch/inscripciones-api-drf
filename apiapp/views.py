from django.db.models import Avg, Count
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Curso, Estudiante, Inscripción
from .serializers import (
    CursoSerializer,
    EstudianteSerializer,
    InscripcionSerializer,
)


class EstudianteViewSet(viewsets.ModelViewSet):
    queryset = Estudiante.objects.all()
    serializer_class = EstudianteSerializer

    @action(detail=True, methods=['get'], url_path='cursos', url_name='cursos_por_estudiante')
    def cursos(self, request, pk=None):
        estudiante = self.get_object()
        cursos = Curso.objects.filter(inscripciones__estudiante=estudiante).distinct()
        serializer = CursoSerializer(cursos, many=True)
        return Response({
            'estudiante': EstudianteSerializer(estudiante).data,
            'cursos': serializer.data,
        })

    @action(detail=False, methods=['get'], url_path='promedio-mayor-90', url_name='estudiantes_promedio_mayor_90')
    def promedio_mayor_90(self, request):
        estudiantes = (
            Estudiante.objects.annotate(promedio=Avg('inscripciones__calificación_final'))
            .filter(promedio__gt=90)
            .order_by('id')
        )
        data = []
        for estudiante in estudiantes:
            item = EstudianteSerializer(estudiante).data
            item['promedio'] = round(float(estudiante.promedio), 2)
            data.append(item)
        return Response({'estudiantes': data})

    @action(detail=False, methods=['get'], url_path='buscar', url_name='buscar_estudiantes')
    def buscar(self, request):
        nombre = request.query_params.get('nombre', '').strip()
        queryset = self.get_queryset()
        if nombre:
            queryset = queryset.filter(nombre__icontains=nombre)
        serializer = EstudianteSerializer(queryset, many=True)
        return Response({
            'estudiantes': serializer.data,
            'query': nombre,
        })


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer

    @action(detail=True, methods=['get'], url_path='estudiantes', url_name='estudiantes_por_curso')
    def estudiantes(self, request, pk=None):
        curso = self.get_object()
        estudiantes = Estudiante.objects.filter(inscripciones__curso=curso).distinct()
        serializer = EstudianteSerializer(estudiantes, many=True)
        return Response({
            'curso': CursoSerializer(curso).data,
            'estudiantes': serializer.data,
        })

    @action(detail=False, methods=['get'], url_path='mas-de-5-estudiantes', url_name='cursos_mas_de_5_estudiantes')
    def mas_de_5_estudiantes(self, request):
        cursos = (
            Curso.objects.annotate(cantidad_estudiantes=Count('inscripciones__estudiante', distinct=True))
            .filter(cantidad_estudiantes__gt=5)
            .order_by('id')
        )
        data = []
        for curso in cursos:
            item = CursoSerializer(curso).data
            item['cantidad_estudiantes'] = curso.cantidad_estudiantes
            data.append(item)
        return Response({'cursos': data})


class InscripciónViewSet(viewsets.ModelViewSet):
    queryset = Inscripción.objects.all()
    serializer_class = InscripcionSerializer
