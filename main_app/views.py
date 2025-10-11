from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView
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

