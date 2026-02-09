from django import forms

from MySite.models import Feedback
# from models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['company', 'role', 'feedback_text']