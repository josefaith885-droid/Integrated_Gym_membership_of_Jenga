from django.contrib import admin
from Authapp.models import contact,Enrollment,Trainer,MembershipPlan

# Register your models here.
admin.site.register(contact)
admin.site.register(Enrollment)
admin.site.register(Trainer)
admin.site.register(MembershipPlan)