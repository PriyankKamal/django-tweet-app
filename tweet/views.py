from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Tweet

@login_required
def tweet_list(request):
    tweets = Tweet.objects.filter(user=request.user)
    return render(request, "tweet/tweet_list.html", {"tweets": tweets})

@login_required
def tweet_create(request):
    if request.method == "POST":
        text = request.POST.get("text")
        Tweet.objects.create(user=request.user, text=text)
        return redirect("/tweet/")
    return render(request, "tweet/tweet_form.html")

@login_required
def tweet_update(request, id):
    tweet = get_object_or_404(Tweet, id=id, user=request.user)
    if request.method == "POST":
        tweet.text = request.POST.get("text")
        tweet.save()
        return redirect("/tweet/")
    return render(request, "tweet/tweet_form.html", {"tweet": tweet})

@login_required
def tweet_delete(request, id):
    tweet = get_object_or_404(Tweet, id=id, user=request.user)
    if request.method == "POST":
        tweet.delete()
        return redirect("/tweet/")
    return render(request, "tweet/tweet_confirm_delete.html", {"tweet": tweet})
