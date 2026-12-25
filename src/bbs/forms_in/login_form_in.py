from django import forms

class LoginFormIn(forms.Form):
    user_id = forms.CharField(
        label = "ID",
        min_length = 4,
        max_length = 25,
        strip = True,
    )
    
    password = forms.CharField(
        label = "パスワード",
        min_length = 4,
        max_length = 64,
        strip = False,
        widget=forms.PasswordInput,
    )
