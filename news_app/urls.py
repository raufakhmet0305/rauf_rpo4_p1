from django.urls import path
from . import views
from .views import search_results

urlpatterns = [
    path('', views.home_page, name='home_page'),
    path("about/", views.about_page, name="about_page"),
    path("faq/", views.faq_page, name="faq_page"),
    path("contact/", views.contact_page, name="contact_page"),
    path('news/read/<int:pk>', views.read_news_page, name='read_news_page'),
    path('news/categories/<int:pk>/', views.news_by_category, name='news_by_category'),
    path('search/news/', views.search_page, name='search_page'),
    path('all/news/', views.all_news, name='all_news'),
    path('search/news/results/', views.search_results, name='search_results')
]