from django.contrib import admin

# Register your models here.

from .models import Contact
from myapp import models
admin.site.register(Contact)

from django.db import models
from django.forms import CheckboxSelectMultiple
from .models import Student
class StudentAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.ManyToManyField: {'widget': CheckboxSelectMultiple},
    }
admin.site.register(Student, StudentAdmin)

from .models import Course
admin.site.register(Course)








