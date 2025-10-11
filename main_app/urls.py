from django.urls import path
from . import views

urlpatterns = [
    # homepage:
    path('', views.homepage, name='homepage'),

    # Course:
    path('courses/', views.CourseListView.as_view(), name='course_list'),
]
