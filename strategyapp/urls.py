from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
from .views import (
    GuideCreateView,
    GuideListView,
    CharacterGuideListView,
    TierListView,
)

app_name = 'strategy'

urlpatterns = [
    # ✅ ホーム画面（攻略記事・キャラランク・フリーチャット欄）
    path('', views.home, name='home'),
    #マイページ
    path('mypage/', views.mypage, name='mypage'),



    # ✅ フリーチャット削除（投稿者または管理者のみ）
    path('chat/delete/<int:pk>/', views.delete_chat_message, name='delete_chat_message'),

    # ✅ コメント削除（投稿者または管理者のみ）
    path('comment/delete/<int:pk>/', views.delete_comment, name='delete_comment'),

    # ✅ ガイド記事関連
    path('guides/', GuideListView.as_view(), name='guide_list'),
    path('guides/<int:pk>/', views.guide_detail, name='guide_detail'),
    path('guide/create/', GuideCreateView.as_view(), name='guide_create'),
    path('guide/delete/<int:pk>/', views.delete_guide, name='delete_guide'),
    path('guides/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('guide/<int:pk>/edit/', views.GuideUpdateView.as_view(), name='guide_edit'),


    # ✅ キャラ関連
    path('character/<int:pk>/', views.character_detail, name='character_detail'),
    path('character/<int:pk>/guides/', CharacterGuideListView.as_view(), name='character_guides'),

    # ✅ キャラランク表
    path('tier-list/', TierListView.as_view(), name='tier_list'),
]

# ✅ メディアファイルの配信（開発環境のみ）
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)