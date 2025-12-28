from django.db import models
from accounts.models import User

class Complaint(models.Model):

    STATUS_CHOICES = (
        ('Submitted', 'Submitted'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Closed', 'Closed'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Submitted'
    )

    admin_review = models.TextField(blank=True, null=True)

    user = models.ForeignKey(
        User,
        related_name='complaints',
        on_delete=models.CASCADE
    )

    assigned_to = models.ForeignKey(
        User,
        related_name='assigned_complaints',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
