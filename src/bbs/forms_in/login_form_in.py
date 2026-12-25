from django import forms


class LoginFormIn(forms.Form):
    user_id = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput, strip=False)
