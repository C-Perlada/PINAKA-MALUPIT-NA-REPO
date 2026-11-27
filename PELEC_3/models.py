
from django.db import models


class Student(models.Model):

    # PERSONAL INFORMATION

    student_number = models.CharField(
        max_length=30,
        unique=True
    )

    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)
    suffix = models.CharField(max_length=20, blank=True)

    birth_date = models.DateField()

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES
    )

    nationality = models.CharField(
        max_length=100,
        default='Filipino'
    )

    religion = models.CharField(max_length=100, blank=True)
    address = models.TextField()
    contact_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)

    # BACKGROUND INFORMATION

    previous_school = models.CharField(
        max_length=200,
        blank=True
    )

    previous_grade_level = models.CharField(
        max_length=50,
        blank=True
    )

    last_school_year = models.CharField(
        max_length=20,
        blank=True
    )

    educational_background = models.TextField(blank=True)

    # GUARDIAN INFORMATION

    guardian_name = models.CharField(max_length=200)

    guardian_relationship = models.CharField(max_length=50)

    guardian_contact = models.CharField(max_length=20)

    guardian_address = models.TextField(blank=True)

    # ENROLLMENT INFORMATION

    school_year = models.CharField(max_length=20)

    grade_level = models.CharField(max_length=50)

    strand = models.CharField(max_length=100, blank=True)

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Enrolled', 'Enrolled'),
        ('Not Enrolled', 'Not Enrolled'),
    ]

    enrollment_status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    date_registered = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.student_number} - {self.full_name}"

    @property
    def full_name(self):
        name = (
            f"{self.first_name} "
            f"{self.middle_name} "
            f"{self.last_name} "
            f"{self.suffix}"
        )
        return " ".join(name.split())