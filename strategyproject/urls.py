from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.decorators import login_required
from ckeditor_uploader import views as ckeditor_views  # ← 追加

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('strategyapp.urls')),
    path('', include('accounts.urls')),

    # パスワードリセット関連
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name="password_reset.html"), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name="password_reset_sent.html"), name="password_reset_done"),
    path('reset/<uidb64>/<token>', auth_views.PasswordResetConfirmView.as_view(template_name="password_reset_form.html"), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name="password_reset_done.html"), name='password_reset_complete'),

    # ✅ CKEditorアップロードビュー（ログインユーザーに許可）
    path('ckeditor/upload/', login_required(ckeditor_views.upload), name='ckeditor_upload'),
    path('ckeditor/browse/', login_required(ckeditor_views.browse), name='ckeditor_browse'),

    # CKEditorのその他URL
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

# ✅ メディアファイルの配信設定（開発環境のみ）
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)