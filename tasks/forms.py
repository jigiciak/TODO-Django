from django import forms
from django.db import IntegrityError
from .models import Task, Tag

class TaskForm(forms.ModelForm):
    due_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    tags_input = forms.CharField(
        required=False,
        label='Tags',
        help_text='Comma-separated (e.g. work, personal, urgent)',
        widget=forms.TextInput(attrs={'placeholder': 'e.g. work, personal'})
    )
    recurrence_end_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Task
        fields = [
            'title',
            'description',
            'completed',
            'due_date',
            'is_recurring',
            'recurrence_interval',
            'recurrence_end_date'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['tags_input'].initial = ', '.join(
                tag.name for tag in self.instance.tags.all()
            )

    def clean_tags_input(self):
        tags_str = self.cleaned_data.get('tags_input', '')
        tag_names = [name.strip().lower() for name in tags_str.split(',') if name.strip()]
        unique_names = set()
        for name in tag_names:
            if name in unique_names:
                raise forms.ValidationError(f"Duplicate tag: '{name}'")
            unique_names.add(name)
        return tag_names

    def save(self, commit=True):
        instance = super().save(commit=False)
        if commit:
            instance.save()
            tag_names = self.cleaned_data.get('tags_input', [])
            tags = []
            for name in tag_names:
                try:
                    name = name.lower()
                    tag, created = Tag.objects.get_or_create(name=name)
                    tags.append(tag)
                except IntegrityError:
                    raise forms.ValidationError(f"Tag '{name}' already exists.")
            instance.tags.set(tags)
        return instance