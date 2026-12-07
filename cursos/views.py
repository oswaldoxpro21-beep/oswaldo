from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Curso, Estudiante

class CursoListView(ListView):
    model = Curso
    template_name = 'cursos/lista.html'
    context_object_name = 'cursos'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(nombre__icontains=query) |
                Q(codigo__icontains=query) |
                Q(profesor__nombre__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context

class EstudianteListView(ListView):
    model = Estudiante
    template_name = 'cursos/lista_estudiantes.html'
    context_object_name = 'estudiantes'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(nombre__icontains=query) |
                Q(apellido__icontains=query) |
                Q(matricula__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context

class CursoDetailView(DetailView):
    model = Curso
    template_name = 'cursos/detalle.html'
    context_object_name = 'curso'

class CursoCreateView(CreateView):
    model = Curso
    template_name = 'cursos/formulario.html'
    fields = ['nombre', 'codigo', 'profesor', 'estudiantes']
    success_url = reverse_lazy('web_lista_cursos')

class CursoUpdateView(UpdateView):
    model = Curso
    template_name = 'cursos/formulario.html'
    fields = ['nombre', 'codigo', 'profesor', 'estudiantes']
    success_url = reverse_lazy('web_lista_cursos')

class CursoDeleteView(DeleteView):
    model = Curso
    template_name = 'cursos/curso_confirm_delete.html'
    success_url = reverse_lazy('web_lista_cursos')
