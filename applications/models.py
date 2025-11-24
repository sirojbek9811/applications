from django.db import models

from users.models import CustomUser


class Application(models.Model):
    new = 'new'
    progress = 'progress'
    done = 'done'

    STATUS_CHOICES = [
        (new, 'Yangi'),
        (progress, 'Jarayonda'),
        (done, 'Yakunlangan'),
    ]

    title = models.CharField(max_length=255)
    body = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=new)
    user = models.ForeignKey(
        CustomUser, 
        on_delete=models.CASCADE, related_name='applications')
    boss = models.ForeignKey(
        CustomUser, on_delete=models.SET_NULL, 
        null=True, blank=True, related_name='boss_applications')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    

class ApplicationPerformance(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='performances')
    performer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='performance_applications')
    status = models.CharField(max_length=20, choices=Application.STATUS_CHOICES, default=Application.new)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Performance by {self.performed_by} on {self.application}"

