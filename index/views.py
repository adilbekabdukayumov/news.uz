from django.shortcuts import render
from .models import News

def news_list(request):
    news_list = News.objects.all()
    return render(request, 'news_list.html', {
        'news_list': news_list
    })
