from django.db import models
from django.utils.timezone import now


# User model
class User(models.Model):
    first_name = models.CharField(null=False, max_length=30, default='john')
    last_name = models.CharField(null=False, max_length=30, default='doe')
    dob = models.DateField(null=True)

    def __str__(self):
        return self.first_name + " " + self.last_name


# Learner model
class Learner(User):
    STUDENT = 'student'
    DEVELOPER = 'developer'
    DATA_SCIENTIST = 'data_scientist'
    DATABASE_ADMIN = 'dba'

    OCCUPATION_CHOICES = [
        (STUDENT, 'Student'),
        (DEVELOPER, 'Developer'),
        (DATA_SCIENTIST, 'Data Scientist'),
        (DATABASE_ADMIN, 'Database Admin'),
    ]

    occupation = models.CharField(
        null=False,
        max_length=20,
        choices=OCCUPATION_CHOICES,
        default=STUDENT
    )
    social_link = models.URLField(max_length=200)

    def __str__(self):
        return (
            "First name: " + self.first_name + ", " +
            "Last name: " + self.last_name + ", " +
            "Date of Birth: " + str(self.dob) + ", " +
            "Occupation: " + self.occupation + ", " +
            "Social Link: " + self.social_link
        )


# Instructor model (One-to-One with User)
class Instructor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_time = models.BooleanField(default=True)
    total_learners = models.IntegerField()

    def __str__(self):
        return (
            "First name: " + self.user.first_name + ", " +
            "Last name: " + self.user.last_name + ", " +
            "Is full time: " + str(self.full_time) + ", " +
            "Total learners: " + str(self.total_learners)
        )


# Course model
class Course(models.Model):
    name = models.CharField(null=False, max_length=100, default='online course')
    description = models.CharField(max_length=500)
    instructors = models.ManyToManyField(Instructor, blank=True)
    learners = models.ManyToManyField(Learner, through='Enrollment', blank=True)

    def __str__(self):
        return "Name: " + self.name + ", Description: " + self.description


# Enrollment lookup table
class Enrollment(models.Model):
    AUDIT = 'audit'
    HONOR = 'honor'
    COURSE_MODES = [
        (AUDIT, 'Audit'),
        (HONOR, 'Honor'),
    ]

    learner = models.ForeignKey(Learner, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date_enrolled = models.DateField(default=now)
    mode = models.CharField(max_length=5, choices=COURSE_MODES, default=AUDIT)

    def __str__(self):
        return self.learner.first_name + " enrolled in " + self.course.name


# Lesson model
class Lesson(models.Model):
    title = models.CharField(max_length=200, default='title')
    course = models.ForeignKey(Course, null=True, on_delete=models.CASCADE)
    content = models.TextField()
