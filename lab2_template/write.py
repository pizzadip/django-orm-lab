# Django specific settings
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")

# Ensure settings are read
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

from crud.models import *
from datetime import date


# -------------------------
# Your code starts from here
# -------------------------

def write_instructors():
    # Add instructors

    # Create a user for John (because Instructor has OneToOne to User)
    user_john = User(first_name='John', last_name='Doe', dob=date(1962, 7, 16))
    user_john.save()

    instructor_john = Instructor(full_time=True, total_learners=30050)
    instructor_john.user = user_john
    instructor_john.save()

    # Create users for other instructors and link them
    user_yan = User(first_name='Yan', last_name='Luo', dob=date(1962, 7, 16))
    user_yan.save()
    instructor_yan = Instructor(full_time=True, total_learners=30050, user=user_yan)
    instructor_yan.save()

    user_joy = User(first_name='Joy', last_name='Li', dob=date(1992, 1, 2))
    user_joy.save()
    instructor_joy = Instructor(full_time=False, total_learners=10040, user=user_joy)
    instructor_joy.save()

    user_peter = User(first_name='Peter', last_name='Chen', dob=date(1982, 5, 2))
    user_peter.save()
    instructor_peter = Instructor(full_time=True, total_learners=2002, user=user_peter)
    instructor_peter.save()

    print("Instructor objects all saved... ")


def write_courses():
    # Add Courses
    course_cloud_app = Course(
        name="Cloud Application Development with Database",
        description="Develop and deploy application on cloud"
    )
    course_cloud_app.save()

    course_python = Course(
        name="Introduction to Python",
        description="Learn core concepts of Python and obtain hands-on "
                    "experience via a capstone project"
    )
    course_python.save()

    print("Course objects all saved... ")


def write_lessons():
    # Add lessons (attach them to an existing course)
    course_python = Course.objects.get(name="Introduction to Python")

    lesson1 = Lesson(title="Lesson 1", course=course_python, content="Object-relational mapping project")
    lesson1.save()

    lesson2 = Lesson(title="Lesson 2", course=course_python, content="Django full stack project")
    lesson2.save()

    print("Lesson objects all saved... ")


def clean_data():
    # Delete all data to start from fresh
    Enrollment.objects.all().delete()
    Lesson.objects.all().delete()
    Course.objects.all().delete()
    Instructor.objects.all().delete()
    Learner.objects.all().delete()
    User.objects.all().delete()


def write_learners():
    # Add Learners
    learner_james = Learner(first_name='James', last_name='Smith', dob=date(1982, 7, 16),
                            occupation='data_scientist',
                            social_link='https://www.linkedin.com/james/')
    learner_james.save()

    learner_mary = Learner(first_name='Mary', last_name='Smith', dob=date(1991, 6, 12),
                           occupation='dba',
                           social_link='https://www.facebook.com/mary/')
    learner_mary.save()

    learner_robert = Learner(first_name='Robert', last_name='Lee', dob=date(1999, 1, 2),
                             occupation='student',
                             social_link='https://www.facebook.com/robert/')
    learner_robert.save()

    learner_david = Learner(first_name='David', last_name='Smith', dob=date(1983, 7, 16),
                            occupation='developer',
                            social_link='https://www.linkedin.com/david/')
    learner_david.save()

    learner_john = Learner(first_name='John', last_name='Smith', dob=date(1986, 3, 16),
                           occupation='developer',
                           social_link='https://www.linkedin.com/john/')
    learner_john.save()

    print("Learner objects all saved... ")


if __name__ == "__main__":
    clean_data()
    write_courses()
    write_instructors()
    write_lessons()
    write_learners()





