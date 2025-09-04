from django.db import models
from django.conf import settings

class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Class(models.Model):
    name = models.CharField(max_length=100)  # e.g., "Grade 10 - A"
    subjects = models.ManyToManyField(Subject, related_name='classes')

    def __str__(self):
        return self.name

class TeacherProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='teacher_profile')
    contact_number = models.CharField(max_length=20)
    qualifications = models.TextField(blank=True)
    subjects_handled = models.ManyToManyField(Subject, related_name='teachers')
    classes_assigned = models.ManyToManyField(Class, related_name='teachers')
    availability_notes = models.TextField(blank=True)
    substitution_preferences = models.TextField(blank=True)
    homeroom_duties = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - Teacher Profile"
class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    roll_number = models.CharField(max_length=20)
    contact_number = models.CharField(max_length=20, blank=True)
    guardians = models.ManyToManyField('ParentProfile', related_name='wards', blank=True)

    def __str__(self):
        return f"{self.user.username} - Student Profile"

class ParentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='parent_profile')
    contact_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - Parent Profile"
