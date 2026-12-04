# File path: C:\hosting\skillscontinua_hosting\village\forms.py
from django import forms
from .models import ForumReply, ForumTopic


class ForumTopicForm(forms.ModelForm):
    PILLAR_CHOICES = [
        ("Solar & Renewable Energy", "Solar & Renewable Energy"),
        ("Hardware & Device Repair", "Hardware & Device Repair"),
        ("CCTV & Networking", "CCTV & Networking"),
        ("Software, Web & AI", "Software, Web & AI"),
        ("Agribusiness & Livestock", "Agribusiness & Livestock"),
        ("Articulation & Communication", "Articulation & Communication"),
        ("Business & Client Pricing", "Business & Client Pricing"),
        ("Study & Certification Help", "Study & Certification Help"),
    ]

    pillar_tag = forms.ChoiceField(
        choices=PILLAR_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        label="Trade / Learning Pillar",
    )

    class Meta:
        model = ForumTopic
        fields = ("title", "pillar_tag", "body")
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "e.g., How do you size a DC surge arrestor for a 5kVA hybrid inverter?",
            }),
            "body": forms.Textarea(attrs={
                "rows": 4,
                "class": "form-control",
                "placeholder": "Describe your setup, measured readings, or question clearly so mentors can help…",
            }),
        }
        labels = {
            "title": "Discussion Title",
            "body": "Details & Field Context",
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if len(title) < 8:
            raise forms.ValidationError("Title is too short — please write at least 8 characters.")
        return title

    def clean_body(self):
        body = self.cleaned_data["body"].strip()
        if len(body) < 15:
            raise forms.ValidationError("Please provide at least 15 characters of context.")
        return body


class ForumReplyForm(forms.ModelForm):
    class Meta:
        model = ForumReply
        fields = ("message",)
        widgets = {
            "message": forms.Textarea(attrs={
                "rows": 4,
                "class": "form-control",
                "placeholder": "Share your experience, ask a follow-up, or help a fellow learner…",
            }),
        }
        labels = {"message": "Your reply"}

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 5:
            raise forms.ValidationError("Reply is too short — please add at least 5 characters.")
        if len(message) > 5000:
            raise forms.ValidationError("Reply is too long (max 5000 characters).")
        return message
