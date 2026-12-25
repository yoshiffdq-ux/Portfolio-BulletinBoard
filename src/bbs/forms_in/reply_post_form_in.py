from django import forms


class ReplyPostFormIn(forms.Form):
    content = forms.CharField()
