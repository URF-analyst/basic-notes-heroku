from django import forms
from datetime import datetime

def get_now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class CommentForm(forms.Form):
    your_name =forms.CharField(max_length=30)
    your_mail = forms.EmailField()
    created = forms.DateTimeField(initial=get_now(), required=False,disabled=True)
    comment_text =forms.CharField(widget=forms.Textarea)

    def __str__(self):
        return f"{self.comment_text} by {self.your_name} at {self.created}"