from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class InstructorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_instructor = models.BooleanField(default=False)

    class Meta:
        db_table = "instructor_profiles"

    def __str__(self):
        role = "Instructor" if self.is_instructor else "Student"
        return f"{self.user.username} ({role})"


class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    instructor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="courses_taught"
    )

    class Meta:
        db_table = "courses"

    def __str__(self):
        return self.title


class Lesson(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True)
    chapter_no = models.IntegerField(null=True, blank=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="lessons"
    )

    class Meta:
        db_table = "lessons"

    def __str__(self):
        prefix = f"Chapter {self.chapter_no} - " if self.chapter_no else ""
        return f"{prefix}{self.title}"
    

class Enrollment(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    username = models.CharField(max_length=150, blank=True)

    class Meta:
        db_table = "course_students"

    def __str__(self):
        return f"{self.student.username} → {self.course.title}"