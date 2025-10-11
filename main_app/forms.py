from django import forms
from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'instructor']

        error_messages = {
            'title': {
                'required': 'Please enter a course title.',
            },
        }
