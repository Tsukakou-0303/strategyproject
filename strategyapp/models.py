from django.db import models
from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField
from django.contrib.auth import get_user_model

User = get_user_model()

class Character(models.Model):
    name = models.CharField("キャラ名", max_length=100)
    image = models.ImageField("キャラ画像", upload_to="characters/")
    tier = models.CharField("ランク", max_length=10, choices=[
        ('新キャラ', '新キャラ'),
        ("SS", "SSランク"),
        ("S", "Sランク"),
        ("A", "Aランク"),
        ("B", "Bランク"),
        ("C", "Cランク"),
    ])

    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField("記事タイトル", max_length=200)
    content = RichTextField("記事本文")
    character = models.ForeignKey(Character, on_delete=models.CASCADE, related_name="articles")
    created_at = models.DateTimeField("作成日時", auto_now_add=True)

    def __str__(self):
        return self.title

class Guide(models.Model):
    title = models.CharField("タイトル", max_length=200)
    content = RichTextUploadingField("本文")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    character = models.ForeignKey(Character, on_delete=models.CASCADE, null=True, blank=True, related_name='guides')

    likes = models.ManyToManyField(User, related_name='liked_guides', blank=True)

    def total_likes(self):
        return self.likes.count()

class Comment(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name='comments')
    display_name = models.CharField("表示名", max_length=50, default="名無しのヒロアカURユーザー")
    text = models.TextField()
    posted_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)  # ← 投稿者情報を追加

    def __str__(self):
        return f"{self.display_name} - {self.guide.title}"

class FreeChatMessage(models.Model):
    text = models.TextField("メッセージ内容")
    display_name = models.CharField("表示名", max_length=50, default="名無しのヒロアカURユーザー")
    posted_at = models.DateTimeField("投稿日時", auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.display_name} - {self.text[:20]}"