from django import forms
from .models import Course, Lesson, Enrollment
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import InstructorProfile
# DONE

# Course Form
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'instructor']

        error_messages = {
            'title': {
                'required': 'Please enter a course title.',
            },
        }



# Lesson Form
class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ['title', 'content', 'chapter_no', 'course']

        error_messages = {
            'title': {
                'required': 'Please enter a lesson title.',
            },
        }



# Enrollment
class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['course', 'student']

        error_messages = {
            'course': {'required': 'Please select a course.'},
            'student': {'required': 'Please select a student.'},
        }



#Sign-up form 
class CustomSignUpForm(UserCreationForm):
    is_instructor = forms.BooleanField(required=False, label="I am an instructor")

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2', 'is_instructor']

    def save(self, commit=True):
        user = super().save(commit=commit)
        InstructorProfile.objects.create(user=user, is_instructor=self.cleaned_data['is_instructor'])
        return user