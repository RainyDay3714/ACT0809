from django import forms
from .models import Tweet
from django.core.exceptions import ValidationError

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ('content', 'image')

    def clean_content(self):
        content = self.cleaned_data['content']
        prohibited_words = ['shit', 'fuck', 'bobo']
        content_lower = content.lower()

        for word in prohibited_words:
            if word in content_lower:
                raise ValidationError("This word is strictly prohibited.")
        return content