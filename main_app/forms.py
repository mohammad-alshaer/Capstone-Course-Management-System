from django import forms
from .models import Course, Lesson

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