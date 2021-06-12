from django import forms
from datetime import datetime
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from captcha.fields import CaptchaField
import random

def get_now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class CommentForm(forms.Form):
    your_name =forms.CharField(max_length=30)
    your_mail = forms.EmailField()
    created = forms.DateTimeField(initial=get_now(), required=False,disabled=True)
    comment_text =forms.CharField(widget=forms.Textarea)

    def __str__(self):
        return f"{self.comment_text} by {self.your_name} at {self.created}"

# Create new user forms here.

captcha_r = [ 'captcha.helpers.math_challenge',
            'captcha.helpers.random_char_challenge',
            'captcha.helpers.word_challenge',
]
class NewUserForm(UserCreationForm):
    email = forms.EmailField(required=True)
    last_name =forms.CharField(max_length=30)
    first_name =forms.CharField(max_length=30)
    captcha = CaptchaField(CAPTCHA_CHALLENGE_FUNCT = random.shuffle(captcha_r))

    class Meta:
        model = User
        fields = ("username", "email","first_name", "last_name","password1","password2")

    def save(self, commit=True):
        user = super(NewUserForm, self).save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user
    
