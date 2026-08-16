from django.contrib import admin
from django.contrib.auth.models import User

from myapp.models import contact_tbl, Signup

# Register your models here.
admin.site.register(contact_tbl)
admin.site.register(Signup)