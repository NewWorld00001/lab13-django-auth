from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post
from .forms import PostForm


#Аутентификация

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Тіркелу сәтті аяқталды.')
            return redirect('home')
        else:
            messages.error(request, 'Форманы дұрыс толтырыңыз.')
    else:
        form = UserCreationForm()

    return render(request, 'myapp/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Логин немесе пароль қате.')

    return render(request, 'myapp/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('home')


# --- Жазбалар ---

def home_view(request):
    posts = Post.objects.all()
    return render(request, 'myapp/home.html', {'posts': posts})


@login_required
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Жазба жасалды.')
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'myapp/create_post.html', {'form': form})


@login_required
def edit_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'Рұқсат жоқ.')
        return redirect('home')

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Жазба өзгертілді.')
            return redirect('home')
    else:
        form = PostForm(instance=post)

    return render(request, 'myapp/edit_post.html', {'form': form, 'post': post})


@login_required
def delete_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'Рұқсат жоқ.')
        return redirect('home')

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Жазба жойылды.')
        return redirect('home')

    return render(request, 'myapp/delete_post.html', {'post': post})


@login_required
def profile_view(request):
    user_posts = Post.objects.filter(author=request.user)
    return render(request, 'myapp/profile.html', {'user_posts': user_posts})
