from rest_framework import serializers

from .models import Curso, Estudiante, Inscripción


class EstudianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudiante
        fields = ['id', 'nombre', 'correo', 'fecha_de_inscripción']


class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = ['id', 'nombre', 'créditos', 'profesor']


class InscripcionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inscripción
        fields = ['id', 'estudiante', 'curso', 'fecha_de_inscripción', 'calificación_final']

    def validate_calificación_final(self, value):
        if value is None:
            raise serializers.ValidationError('La calificación es obligatoria.')
        if value < 0 or value > 100:
            raise serializers.ValidationError('La calificación debe estar entre 0 y 100.')
        return value

    def validate(self, data):
        estudiante = data.get('estudiante')
        curso = data.get('curso')

        if Inscripción.objects.filter(estudiante=estudiante, curso=curso).exists():
            raise serializers.ValidationError(
                'El estudiante ya está inscrito en este curso.'
            )

        return data
