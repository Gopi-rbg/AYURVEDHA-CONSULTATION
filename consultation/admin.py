from django.contrib import admin
from .models import Doctor, Appointment, Question, Answer

admin.site.register(Doctor)
admin.site.register(Appointment)
admin.site.register(Question)
admin.site.register(Answer)
