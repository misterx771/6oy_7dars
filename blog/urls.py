from django.urls import path
from .views import (
    IndexView,
    DetailPostView,
    CreatePostView,
    EditPostView,
    DeletePostView
)

app_name = 'blog'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('post/<int:pk>/', DetailPostView.as_view(), name='detail_post'),
    path('post/create/', CreatePostView.as_view(), name='create_post'),
    path('post/<int:pk>/edit/', EditPostView.as_view(), name='edit_post'),
    path('post/<int:pk>/delete/', DeletePostView.as_view(), name='delete_post'),
]
