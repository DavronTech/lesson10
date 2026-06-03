from django.shortcuts import render, redirect, get_object_or_404
from .models import News



def news_list(request):
    news = News.objects.all().order_by('-id')
    return render(request, 'news_list.html', {'news': news})


def news_detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    return render(request, 'news_detail.html', {'news': news_item})



def news_create(request):
    if request.method == 'POST':
        News.objects.create(
            title=request.POST.get('title'),
            body=request.POST.get('body')
        )
        return redirect('news-list')

    return render(request, 'news_create.html')


def news_update(request, pk):
    news_item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        news_item.title = request.POST.get('title')
        news_item.body = request.POST.get('body')
        news_item.save()

        return redirect('news-detail', pk=pk)

    return render(request, 'news_update.html', {'news': news_item})



def news_delete(request, pk):
    news_item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        news_item.delete()
        return redirect('news-list')

    return render(request, 'news_delete.html', {'news': news_item})

