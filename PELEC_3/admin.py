
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = [
        'student_number',
        'first_name',
        'last_name',
        'grade_level',
        'school_year',
        'enrollment_status',
    ]

    list_filter = [
        'gender',
        'grade_level',
        'school_year',
        'enrollment_status',
    ]

    search_fields = [
        'student_number',
        'first_name',
        'last_name',
    ]

    ordering = ['last_name']
