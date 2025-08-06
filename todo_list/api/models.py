from django.db import models

class Task(models.Model):
    task = models.CharField(max_length=100)
    is_completed = models.BooleanField(default=False)

    @property
    def status(self):
        return "completed" if self.is_completed else "not completed"