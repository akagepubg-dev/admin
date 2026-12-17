from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from .views import (
    HomeView,
    UserView, DetailUserView, CreateUserView, DeleteUserView,UpdateUserView,
    BookView, DetailBookView, CreateBookView, DeleteBookView,UpdateBookView,
    UserBookView, DetailUserBookView, CreateUserBookView, DeleteUserBookView,UpdateUserBookView,
    VideoView, CreateVideoView, DetailVideoView, DeleteVideoView, UpdateVideoView,

)

urlpatterns = [
    path(
        'login/',
        LoginView.as_view(
            template_name='login.html',
            redirect_authenticated_user= True,
        ),
        name='login'

    ),

    path('logout/',LogoutView.as_view(), name='logout'),

    path('', HomeView.as_view(),name='home'),

    path('book/', BookView.as_view(), name='books'),
    path('books/<int:pk>', DetailBookView.as_view(), name='book'),
    path('create-book/', CreateBookView.as_view(), name='create_book'),
    path('book/<int:pk>/delete/', DeleteBookView.as_view(), name='delete_book'),
    path('books/<int:pk>/update/', UpdateBookView.as_view(), name='update_book'),

    path('users/', UserView.as_view(),name='users'),
    path("user/<int:pk>/", DetailUserView.as_view(), name="detail_user"),
    path("user/create/", CreateUserView.as_view(), name="create_user"),
    path('user/<int:pk>/delete/',DeleteUserView.as_view(),name='delete_user'),
    path('user/<int:pk>/update/',UpdateUserView.as_view(),name='update_user'),

    path('userbooks/', UserBookView.as_view(), name='userbooks'),
    path('userbook/<int:pk>/', DetailUserBookView.as_view(), name='userbook'),
    path('userbooks/create/', CreateUserBookView.as_view(), name='create_userbook'),
    path('userbooks/<int:pk>/delete/', DeleteUserBookView.as_view(), name='delete_userbook'),
    path('userbooks/<int:pk>/update/', UpdateUserBookView.as_view(), name='update_userbook'),

    path('videos/', VideoView.as_view(), name='videos'),
    path('videos/<int:pk>/', DetailVideoView.as_view(), name='detail_videos'),
    path('videos/create/', CreateVideoView.as_view(), name='create_video'),
    path('videos/<int:pk>/delete/', DeleteVideoView.as_view(), name='delete_video'),
    path('video/<int:pk>/update/', UpdateVideoView.as_view(), name='update_video'),
]