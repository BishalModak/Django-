from django.shortcuts import render
from .models import Post
# Create your views here.

def home(request):

    user_data={
        "title" : "Django Course",
        "code" : "DJ001",
        "content" : "Django is a high lavel python framework",
        "created_at" : "2024-12-25"

    }

    return render(request, 'blog/home.html',user_data)


def posts(request):

    posts_list = Post.objects.all() #db ar joto data ase post ar modde shob show korbe
    # posts_list=[
    #     {
    #         "title": "Introduction to Django ORM",
    #         "content": "Learn how to work with databases using Django's Object-Relational Mapping",
    #         "author": "Alice Brown",
    #         "created_at": "2024-12-21"
    #     },
    #     {
    #         "title": "Building REST APIs with Django",
    #         "content": "A comprehensive guide to creating RESTful web services",
    #         "author": "Charlie Wilson",
    #         "created_at": "2024-12-23"
    #     },
    #     {
    #         "title": "Django Security Tips",
    #         "content": "Essential security practices for production Django applications",
    #         "author": "Eve Davis",
    #         "created_at": "2024-12-25"
    #     }
    # ]
    # print(posts_list)
    return render(request, 'blog/posts.html', {'posts': posts_list})  #{'posts': posts_list} ekhane posts part diye amra frontend ar kache data link korchi ar porer 'posts_list' eta diye variable bujhay
