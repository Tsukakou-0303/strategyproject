from django import forms
from .models import Comment, Guide, FreeChatMessage
from ckeditor_uploader.widgets import CKEditorUploadingWidget

# ✅ ガイド記事投稿フォーム
class GuideForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget())

    class Meta:
        model = Guide
        fields = ['title', 'content', 'character']

# ✅ ガイド記事へのコメントフォーム
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'コメントを入力してください',
            }),
        }

# ✅ フリーチャット欄の投稿フォーム
class FreeChatForm(forms.ModelForm):
    class Meta:
        model = FreeChatMessage
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': '気軽にコメントしてね',
                'class': 'form-control',
            }),
        }