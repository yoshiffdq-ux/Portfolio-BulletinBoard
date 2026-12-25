from django import forms



from django.db import transaction
from ..models import Thread, Reply


class thread_post_form_in(forms.Form):
    # クラス図のフィールド（属性）を定義
   
    title = forms.CharField(
        required=True,
        error_messages={"required": "タイトルを入力してください。"},
    )
    body = forms.CharField(
        required=True,
        error_messages={"required": "本文を入力してください。"},
    )

    # 1. タイトルの空白除去・空チェック・重複チェック
    def clean_title(self):
        title = (self.cleaned_data.get("title") or "").strip()
        if not title:
            raise forms.ValidationError("タイトルを入力してください。")

        if Thread.objects.filter(title=title).exists():
            raise forms.ValidationError("タイトルが重複しています")

        return title

    # 2. 本文の空白チェック
    def clean_body(self):
        body = self.cleaned_data.get("body") or ""
        if not body.strip():
            raise forms.ValidationError("本文を入力してください。")
        return body

    # 3. トランザクションを使ったDB保存処理
    def save(self, user):
        with transaction.atomic():
            new_thread = Thread.objects.create(
                user=user,
                title=self.cleaned_data["title"],
            )
    # 4. スレッド本文をレス番号1にする処理
            Reply.objects.create(
                thread=new_thread,
                user=user,
                number=1,
                body=self.cleaned_data["body"],
            )
        return new_thread

    
   
