from django.urls import path
from . import views

urlpatterns = [
    path('', views.tweet_list, name="tweet_list"),
    path('create/', views.tweet_create, name="tweet_create"),
    path('<int:id>/update/', views.tweet_update, name="tweet_update"),
    path('<int:id>/delete/', views.tweet_delete, name="tweet_delete"),
]
