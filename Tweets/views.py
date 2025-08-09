from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import TweetForm

def create_tweet(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('create_tweet'))
    else:
        form = TweetForm()

    return render(request, 'tweet_form.html', {'form': form})
