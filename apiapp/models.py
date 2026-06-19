from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Estudiante(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    fecha_de_inscripción = models.DateField()

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.nombre


class Curso(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    créditos = models.IntegerField()
    profesor = models.CharField(max_length=100)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.nombre


class Inscripción(models.Model):
    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.CASCADE,
        related_name='inscripciones'
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name='inscripciones'
    )
    fecha_de_inscripción = models.DateField()
    calificación_final = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    class Meta:
        unique_together = ('estudiante', 'curso')
        ordering = ['id']

    def __str__(self):
        return f"{self.estudiante} -> {self.curso}"
