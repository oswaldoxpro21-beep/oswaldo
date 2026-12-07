from django import forms
from .models import Curso, Estudiante
class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'email', 'matricula']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Juan'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Pérez'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Ej. juan@correo.com'}),
            'matricula': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. A001'}),
        }

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['nombre', 'codigo', 'profesor', 'estudiantes']
        labels = {
            'nombre': 'Nombre del Curso',
            'codigo': 'Código Único',
            'profesor': 'Profesor Asignado (ForeignKey)',
            'estudiantes': 'Estudiantes Inscritos (ManyToManyField)',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Programación Python'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. PY101'}),
            'profesor': forms.Select(attrs={'class': 'form-select'}),
            'estudiantes': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '5'}),
        }

    def clean_codigo(self):
        codigo = self.cleaned_data.get('codigo')
        
        if len(codigo) < 4:
            raise forms.ValidationError("El código del curso debe tener al menos 4 caracteres.")
        
        return codigo.upper()

from django.db import models

# ... aquí van tus otros modelos (Profesor, Curso, etc.) ...

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, default="")
    email = models.EmailField(unique=True)
    matricula = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

