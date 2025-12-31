# Django specific settings
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

from crud.models import *


# 1) Find learners with last name "Smith"
print("1. Find learners with last name `Smith`:")
learners_smith = Learner.objects.filter(last_name="Smith")
for learner in learners_smith:
    print(learner)
print("\n")

# 2) Order by dob descending (youngest first) and select first two
print("2. Find top two youngest learners:")
learners = Learner.objects.order_by("-dob")[0:2]
for learner in learners:
    print(learner)
