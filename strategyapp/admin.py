from django.contrib import admin
from django import forms
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from .models import Character, Article
from .models import Guide, Comment

# CKEditor付きフォーム
class ArticleAdminForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget())

    class Meta:
        model = Article
        fields = '__all__'

# キャラ管理
@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ('name', 'tier')
    search_fields = ('name',)
    list_filter = ('tier',)

# 攻略記事管理
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    form = ArticleAdminForm
    list_display = ("title", "character", "created_at")
    search_fields = ("title", "content")
    list_filter = ("character", "created_at")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)

@admin.register(Guide)
class GuideAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_at")
    search_fields = ("title", "content")
    list_filter = ("created_at",)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("display_name", "guide", "posted_at")  # ← 'name' を 'display_name' に変更
    search_fields = ("display_name", "text")               # ← 同様に変更
    list_filter = ("posted_at",)