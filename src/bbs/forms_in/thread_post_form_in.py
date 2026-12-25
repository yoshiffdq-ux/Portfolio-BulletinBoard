from django import forms


class ThreadPostFormIn(forms.Form):
    thread_id = forms.CharField()
    content = forms.CharField()
