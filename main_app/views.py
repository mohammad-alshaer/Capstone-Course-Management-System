from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy

from .models import Course
from .forms import CourseForm
# Create your views here.

def homepage(request):
    return render(request, 'main_app/homepage.html')

class CourseListView(ListView):
    model = Course
    template_name = 'courses/course-list.html' 
    context_object_name = 'courses'


class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course-form.html'
    success_url = reverse_lazy('course_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Create'
        return context

class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course-form.html'
    success_url = reverse_lazy('course_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Update'
        return context
    
class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'courses/course-delete.html'
    success_url = reverse_lazy('course_list')

class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course-details.html'
    context_object_name = 'course'