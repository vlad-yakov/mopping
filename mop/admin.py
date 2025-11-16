from django.contrib import admin

from .models import Order, Service, Transaction, Feedback

admin.site.register(Order)
admin.site.register(Service)
admin.site.register(Transaction)
admin.site.register(Feedback)