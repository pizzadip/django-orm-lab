# Django specific settings
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

from crud.models import *


print("1. Find a single instructor with first name `Yan`")
instructor_yan = Instructor.objects.get(user__first_name="Yan")
print(instructor_yan)
print("\n")

# Note that there is no instructor with first name `Andy`
# So the manager will throw an exception
try:
    instructor_andy = Instructor.objects.get(user__first_name="Andy")
except Instructor.DoesNotExist:
    print("2. Try to find a non-existing instructor with first name `Andy`")
    print("Instructor Andy doesn't exist")
print("\n")

print("3. Find all part time instructors: ")
part_time_instructors = Instructor.objects.filter(full_time=False)
for inst in part_time_instructors:
    print(inst)
print("\n")

print("4. Find all full time instructors with First Name starts with `Y` and learners count greater than 30000")
full_time_instructors = Instructor.objects.filter(
    full_time=True,
    total_learners__gt=30000,
    user__first_name__startswith='Y'
)
for inst in full_time_instructors:
    print(inst)
print("\n")

print("5. Find all full time instructors with First Name starts with `Y` and learners count greater than 30000")
# Same query shown again (matches the lab step structure)
full_time_instructors = Instructor.objects.filter(
    full_time=True,
    total_learners__gt=30000,
    user__first_name__startswith='Y'
)
for inst in full_time_instructors:
    print(inst)
