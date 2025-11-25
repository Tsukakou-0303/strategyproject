from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Guide, Character, Comment, FreeChatMessage
from .forms import GuideForm, CommentForm, FreeChatForm
from ckeditor_uploader.views import upload
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Guide
from django.contrib.auth.decorators import login_required
from .models import Guide
from django.views.generic import UpdateView
from django.contrib.auth.mixins import UserPassesTestMixin

custom_upload_view = login_required(upload)



# ✅ ホーム画面（攻略記事・キャラランク・フリーチャット）
def home(request):
    guides = Guide.objects.order_by('-created_at')[:6]
    characters = Character.objects.all()
    tiers = [('新キャラ', '新キャラ'),('SS', 'SSランク'), ('S', 'Sランク'), ('A', 'Aランク'), ('B', 'Bランク'), ('C', 'Cランク')]
    chat_messages = FreeChatMessage.objects.order_by('-posted_at')[:20]

    if request.method == 'POST':
        form = FreeChatForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.display_name = "名無しのヒロアカURユーザー"
            if request.user.is_authenticated:
                message.author = request.user
            message.save()
            return redirect('strategy:home')
    else:
        form = FreeChatForm()

    return render(request, 'home.html', {
        'guides': guides,
        'characters': characters,
        'tiers': tiers,
        'chat_messages': chat_messages,
        'form': form,
    })

# ✅ フリーチャット削除（投稿者本人または管理者のみ）
@login_required
def delete_chat_message(request, pk):
    message = get_object_or_404(FreeChatMessage, pk=pk)
    if request.user == message.author or request.user.is_staff:
        message.delete()
        return redirect('strategy:home')
    else:
        return HttpResponseForbidden("このコメントは削除できません。")

# ✅ コメント削除（投稿者本人または管理者のみ）
@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.user == comment.author or request.user.is_staff:
        guide_id = comment.guide.id
        comment.delete()
        return redirect('strategy:guide_detail', pk=guide_id)
    else:
        return HttpResponseForbidden("このコメントは削除できません。")

# ✅ ガイド記事削除（投稿者本人または管理者のみ）
@login_required
def delete_guide(request, pk):
    guide = get_object_or_404(Guide, pk=pk)
    if request.user == guide.author or request.user.is_staff:
        guide.delete()
        return redirect('strategy:guide_list')
    else:
        return HttpResponseForbidden("このガイドは削除できません。")

@login_required
def toggle_like(request, pk):
    guide = get_object_or_404(Guide, pk=pk)
    if request.user in guide.likes.all():
        guide.likes.remove(request.user)
    else:
        guide.likes.add(request.user)
    return redirect('strategy:guide_detail', pk=pk)

# ✅ ガイド記事の新規投稿
class GuideCreateView(LoginRequiredMixin, CreateView):
    model = Guide
    form_class = GuideForm
    template_name = 'guide_form.html'
    success_url = reverse_lazy('strategy:home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

# ✅ ガイド記事一覧
class GuideListView(ListView):
    model = Guide
    template_name = 'guide_list.html'
    context_object_name = 'guides'
    ordering = ['-created_at']

# ✅ キャラ詳細ページ（ガイド記事一覧付き）
def character_detail(request, pk):
    character = get_object_or_404(Character, pk=pk)
    guides = character.guides.order_by('-created_at')
    return render(request, 'character_detail.html', {
        'character': character,
        'guides': guides,
    })

# ✅ ガイド記事詳細ページ（コメント付き）
def guide_detail(request, pk):
    guide = get_object_or_404(Guide, pk=pk)
    comments = guide.comments.order_by('-posted_at')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.guide = guide
            comment.display_name = "名無しのヒロアカURユーザー"
            if request.user.is_authenticated:
                comment.author = request.user
            comment.save()
            return redirect('strategy:guide_detail', pk=guide.pk)
    else:
        form = CommentForm()

    return render(request, 'guide_detail.html', {
        'guide': guide,
        'comments': comments,
        'form': form,
    })

# ✅ キャラランク表ページ
class TierListView(TemplateView):
    template_name = 'tier_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['characters'] = Character.objects.all()
        context['tiers'] = [
            ('新キャラ', '新キャラ'),
            ('SS', 'SSランク'),
            ('S', 'Sランク'),
            ('A', 'Aランク'),
            ('B', 'Bランク'),
            ('C', 'Cランク'),
        ]
        return context

# ✅ キャラ別ガイド記事一覧ページ
class CharacterGuideListView(ListView):
    model = Guide
    template_name = 'character_guides.html'
    context_object_name = 'guides'

    def get_queryset(self):
        character_id = self.kwargs['pk']
        return Guide.objects.filter(character__id=character_id).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['character'] = Character.objects.get(pk=self.kwargs['pk'])
        return context

@login_required
def mypage(request):
    my_guides = Guide.objects.filter(author=request.user).order_by('-created_at')
    liked_guides = Guide.objects.filter(likes=request.user).order_by('-created_at')
    return render(request, 'mypage.html', {
    'my_guides': my_guides,
    'liked_guides': liked_guides,
})

#ガイド記事編集
class GuideUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Guide
    form_class = GuideForm
    template_name = 'guide_form.html'  # 新規投稿と同じフォームを再利用
    success_url = reverse_lazy('strategy:guide_list')

    # ✅ 投稿者本人だけが編集できるように制御
    def test_func(self):
        guide = self.get_object()
        return self.request.user == guide.author or self.request.user.is_staff

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)