from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta
from django.utils import timezone

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def save(self, *args, **kwargs):
        self.name = self.name.lower()
        super().save(*args, **kwargs)
        
    def __str__(self):
        return self.name
    
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, blank=True)
    is_recurring = models.BooleanField(default=False)
    recurrence_interval = models.CharField(
        max_length=20,
        choices=[
            ('daily', 'Daily'),
            ('weekly', 'Weekly'),
            ('monthly', 'Monthly'),
        ],
        blank=True,
        null=True
    )
    recurrence_end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title
    
    def create_next_occurrence(self):
        if not self.is_recurring or not self.recurrence_interval:
            return None
        
        next_due_date = self.due_date
        if self.recurrence_interval == 'daily':
            next_due_date += timedelta(days=1)
        elif self.recurrence_interval == 'weekly':
            next_due_date += timedelta(weeks=1)
        elif self.recurrence_interval == 'monthly':
            try:
                next_due_date = next_due_date.replace(month=next_due_date.month + 1)
            except ValueError:
                if next_due_date.month == 12:
                    next_due_date = next_due_date.replace(year=next_due_date.year + 1, month=1)
                else:
                    next_due_date = next_due_date.replace(month=next_due_date.month + 1, day=1)
        
        if self.recurrence_end_date and next_due_date > self.recurrence_end_date:
            return None
        
        exists = Task.objects.filter(
            title=self.title,
            due_date=next_due_date,
            is_recurring=True,
            recurrence_interval=self.recurrence_interval,
        ).exists()

        if not exists:
            new_task = Task.objects.create(
                title=self.title,
                description=self.description,
                user=self.user,
                due_date=next_due_date,
                is_recurring=self.is_recurring,
                recurrence_interval=self.recurrence_interval,
                recurrence_end_date=self.recurrence_end_date
            )
            new_task.tags.set(self.tags.all())
            return new_task
        return None
    
    @property
    def is_overdue(self):
        if self.due_date and not self.completed:
            return self.due_date < timezone.now().date()
        return False
    
    @property
    def completed_late(self):
        if self.completed and self.due_date and self.completed_at:
            return self.completed_at.date() > self.due_date
        return False