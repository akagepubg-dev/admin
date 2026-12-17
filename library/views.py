from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import User, Book , UserBook, Video
from .forms import UserForm, BookForm, UserBookForm, VideoForm


class HomeView(View):
    def get(self, request):
        return render(
            request,
            "home.html"
        )

class BookView(LoginRequiredMixin ,View):
    def get(self, request):
        search = request.GET.get("search", "").strip()

        books = Book.objects.all()

        if search:
            books = books.filter(
                title__icontains=search
            ) | books.filter(
                author__icontains=search
            )

        return render(
            request,
            "book/book_list.html",
            {
                "books": books,
                "search": search,
            }
        )
class DetailBookView(View):
    def get(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        return render(
            request,
            "book/detail_book.html",
            {
                "book": book
            }
        )
class CreateBookView(View):
    def get(self, request):
        form = BookForm()

        return render(
            request,
            "book/create_book.html",
            {
                "form": form
            }
        )

    def post(self, request):
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("books")

        return render(
            request,
            "book/create_books.html",
            {
                "form": form
            }
        )

class DeleteBookView(View):
    def post(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        book.delete()
        return redirect('books')


class UpdateBookView(LoginRequiredMixin, View):
    def get(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        form = BookForm(instance=book)

        return render(
            request,
            'book/update_book.html',
            {
                'form': form
            }
        )

    def post(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('books')

        return render(
            request,
            'book/update_book.html',
            {
                'form': form
            }
        )

class UserView(LoginRequiredMixin,View):
    def get(self, request):
        search = request.GET.get("search", "").strip()

        users = User.objects.all()

        if search:
            users = users.filter(
                first_name__icontains=search
            ) | users.filter(
                last_name__icontains=search
            )

        return render(
            request,
            "user/user_list.html",
            {
                "users": users,
                "search": search,
            }
        )
class DetailUserView(View):
    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        return render(
            request,
            "user/detail_user.html",
            {
                "user": user
            }
        )

class CreateUserView(View):
    def get(self, request):
        form = UserForm()
        return render(
            request,
            "user/create_user.html",
            {
                "form": form
            }
        )



    def post(self, request):
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("users")
        return render(
            request,
            "user/create_user.html",
            {
                "form": form
            }
        )

class DeleteUserView(View):

    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        return render(request, 'delete_user.html', {'user': user})

    def post(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        user.delete()
        return redirect('users')



class UpdateUserView(LoginRequiredMixin, View):
    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        form = UserForm(instance=user)

        return render(
            request,
            'user/update_user.html',
            {
                'form': form
            }
        )

    def post(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        form = UserForm(request.POST, instance=user)

        if form.is_valid():
            form.save()
            return redirect('users')

        return render(
            request,
            'user/update_user.html',
            {
                'form': form
        }
 )

class UserBookView(LoginRequiredMixin,View):
    def get(self, request):
        search = request.GET.get("search", "")

        if search:
            userbooks = UserBook.objects.filter(
                Q(book__title__icontains=search) |
                Q(book__author__icontains=search)
            )
        else:
            userbooks = UserBook.objects.all()

        return render(
            request,
            "userbook/userbook_list.html",
            {
                "userbooks": userbooks,
                "search": search,
            }
        )

class DetailUserBookView(View):
    def get(self, request, pk):
        userbook = UserBook.objects.get(pk=pk)
        return render(
            request,
            "userbook/detail_userbook.html",
            {
                "userbook": userbook
            }
        )
class CreateUserBookView(View):
    def get(self, request):
        form = UserBookForm()
        return render(
            request,
            "userbook/create_userbook.html",
            {
                "form": form
            }
        )
    def post(self, request):
        form = UserBookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("userbooks")
        return render(
            request,
            "userbook/create_userbook.html",
            {
                "form": form
            }
        )
class DeleteUserBookView(View):
    def post(self, request, pk):
        userbook = get_object_or_404(UserBook, pk=pk)
        userbook.delete()
        return redirect('userbooks')
    def get(self, request, pk):
        userbook = get_object_or_404(UserBook, pk=pk)
        return render(
            request,
            "userbook/delete_userbook.html",
            {
                "userbook": userbook
            }
        )


class UpdateUserBookView(LoginRequiredMixin, View):
    def get(self, request, pk):
        userbook = get_object_or_404(UserBook, pk=pk)
        form = UserBookForm(instance=userbook)

        return render(
            request,
            'userbook/update_userbook.html',
            {
                'form': form
            }
        )

    def post(self, request, pk):
        userbook = get_object_or_404(UserBook, pk=pk)
        form = UserBookForm(request.POST, instance=userbook)

        if form.is_valid():
            form.save()
            return redirect('userbooks')

        return render(
            request,
            'userbook/update_userbook.html',
            {
                'form': form
            }
        )

class VideoView(LoginRequiredMixin, View):
    def get(self, request):
        videos = Video.objects.all()

        return render(request, 'video/videos.html', {
            'videos': videos
        })


class CreateVideoView(View):
    def get(self, request):
        form = VideoForm()

        return render(request, 'video/create_video.html', {
            'form': form
        })

    def post(self, request):
        form = VideoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('videos')

        return render(request, 'video/create_video.html', {
            'form': form
        })


class DetailVideoView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)

        return render(request, 'video/detail_videos.html', {
            'video': video
        })


class DeleteVideoView(View):
    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        video.delete()
        return redirect('videos')
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return request(
            request,
            "video/delete_video.html",
            {
                "video": video
            }

        )

class UpdateVideoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        form = VideoForm(instance=video)
        return render(
            request,
            'video/update_video.html',
            {
                'form': form
            }
        )
    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        form = VideoForm(request.POST, request.FILES, instance=video)
        if form.is_valid():
            form.save()
            return redirect('videos')
        return render(
            request,
            'video/update_video.html',
            {
                'form': form
            }
        )
