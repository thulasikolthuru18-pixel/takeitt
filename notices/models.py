from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ('exam', 'Exams'),
    ('holiday', 'Holidays'),
    ('event', 'Events'),
    ('general', 'General'),
]

URGENCY_CHOICES = [
    ('normal', 'Normal'),
    ('urgent', 'Urgent'),
]

class Notice(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='general')
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='normal')  # ✅ new
    expiry_date = models.DateField(null=True, blank=True)  # ✅ new
    created_at = models.DateTimeField(auto_now_add=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def _str_(self):
        return self.title