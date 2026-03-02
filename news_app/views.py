from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Adv
from django.db.models import Q
from django.db.models.functions import Random



def home_page(request, posts=None):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.order_by('?')[:5]
    advs = Adv.objects.order_by('?')[:4]
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs
    }
    return render(request, "index.html", context )

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = Adv.objects.order_by('?')[:4]
    context = {
        'category': category,
        'posts': posts,
        'advs': advs
    }
    return render(request, "news-by-category.html", context)

def search_page(request):
    advs = Adv.objects.order_by('?')[:4]
    context = {
        'advs': advs
    }
    return render(request, "search.html", context)

def search_results(request):
    query = request.GET.get('q')
    results = []
    advs = Adv.objects.order_by('?')[:4]
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    context = {
        'query': query,
        'results': results,
        'advs': advs
    }
    return render(request, "search-results.html", context)

def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)

    related_posts = (
        Post.objects
        .filter(category=post.category)
        .exclude(pk=post.pk)
        .order_by(Random())[:4]
    )

    advs = Adv.objects.order_by(Random())[:4]
    categories = Category.objects.all()

    return render(request, "read-news.html", {
        "post": post,
        "related_posts": related_posts,
        "advs": advs,
        "categories": categories,
    })
def all_news(request):
    posts = Post.objects.all()
    advs = Adv.objects.order_by('?')[:4]
    context = {
        'posts': posts,
        'advs': advs
    }
    return render(request, "all-news.html", context)

from .models import Category, Adv

def _base_context():
    return {
        "categories": Category.objects.all(),
        "advs": Adv.objects.order_by(Random())[:4],
    }

def about_page(request):
    ctx = _base_context()
    return render(request, "about.html", ctx)

def faq_page(request):
    ctx = _base_context()
    return render(request, "faq.html", ctx)

def contact_page(request):
    ctx = _base_context()
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        ctx["success"] = True
        ctx["name"] = name
        ctx["email"] = email
        ctx["message"] = message

    return render(request, "contact.html", ctx)




