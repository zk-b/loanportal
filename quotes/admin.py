from django.contrib import admin

from .models import Broker, Loan

admin.site.register(Broker)
admin.site.register(Loan)
