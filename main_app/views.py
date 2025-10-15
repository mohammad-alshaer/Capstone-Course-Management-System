from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy

from .models import Course, Lesson, Enrollment
from .forms import CourseForm, LessonForm, EnrollmentForm

from .forms import CustomSignUpForm
from django.contrib.auth.models import User

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import HttpResponseForbidden
# Create your views here.

# Homepage
def homepage(request):
    return render(request, 'main_app/homepage.html')



# Course
class CourseListView(ListView):
    model = Course
    template_name = 'courses/course-list.html' 
    context_object_name = 'courses'


class CourseCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course-form.html'
    success_url = reverse_lazy('course_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Create'
        return context
    
    def test_func(self):
        return hasattr(self.request.user, 'instructorprofile') and self.request.user.instructorprofile.is_instructor

    def handle_no_permission(self):
        return HttpResponseForbidden("Access denied: only instructors can create courses.")

    def get_form(self, *args, **kwargs):
        form = super().get_form(*args, **kwargs)
        form.fields['instructor'].queryset = User.objects.filter(id=self.request.user.id)
        return form

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)
    
class CourseUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course-form.html'
    success_url = reverse_lazy('course_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Update'
        return context
    
    def test_func(self):
        return hasattr(self.request.user, 'instructorprofile') and self.request.user.instructorprofile.is_instructor

    def handle_no_permission(self):
        return HttpResponseForbidden("Access denied: only instructors can edit courses.")

    
class CourseDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Course
    template_name = 'courses/course-delete.html'
    success_url = reverse_lazy('course_list')

    def test_func(self):
        return hasattr(self.request.user, 'instructorprofile') and self.request.user.instructorprofile.is_instructor

    def handle_no_permission(self):
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Access denied: only instructors can delete courses.")

class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course-details.html'
    context_object_name = 'course'




# Lesson
class LessonListView(ListView):
    model = Lesson
    template_name = 'lessons/lesson-list.html'
    context_object_name = 'lessons'

class LessonCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Lesson
    form_class = LessonForm
    template_name = 'lessons/lesson-form.html'
    success_url = reverse_lazy('lesson_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Create'
        return context
    
    def test_func(self):
        return hasattr(self.request.user, 'instructorprofile') and self.request.user.instructorprofile.is_instructor

    def handle_no_permission(self):
        return HttpResponseForbidden("Access denied: only instructors can create lessons.")

    
class LessonUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Lesson
    form_class = LessonForm
    template_name = 'lessons/lesson-form.html'
    success_url = reverse_lazy('lesson_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Update'
        return context
    
    def test_func(self):
        return hasattr(self.request.user, 'instructorprofile') and self.request.user.instructorprofile.is_instructor

    def handle_no_permission(self):
        return HttpResponseForbidden("Access denied: only instructors can update lessons.")


class LessonDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Lesson
    template_name = 'lessons/lesson-delete.html'
    success_url = reverse_lazy('lesson_list')


    def test_func(self):
        return hasattr(self.request.user, 'instructorprofile') and self.request.user.instructorprofile.is_instructor

    def handle_no_permission(self):
        return HttpResponseForbidden("Access denied: only instructors can delete lessons.")

class LessonDetailView(DetailView):
    model = Lesson
    template_name = 'lessons/lesson-details.html'
    context_object_name = 'lesson'




# Enrollment
class EnrollmentListView(LoginRequiredMixin, ListView):
    model = Enrollment
    template_name = 'enrollments/enrollment-list.html'
    context_object_name = 'enrollments'

class EnrollmentCreateView(LoginRequiredMixin, CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollments/enrollment-form.html'
    success_url = reverse_lazy('enrollment_list')

    def form_valid(self, form):
        form.instance.student = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'Create'
        return context
    
class EnrollmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Enrollment
    template_name = 'enrollments/enrollment-delete.html'
    success_url = reverse_lazy('enrollment_list')
    
    def get_queryset(self):
        return super().get_queryset().filter(student=self.request.user)


# Sign-up
class SignUpView(CreateView):
    form_class = CustomSignUpForm
    template_name = 'registration/sign-up.html'
    success_url = reverse_lazy('login')
