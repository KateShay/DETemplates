from django.shortcuts import render
from .models import Genre, Book
from django.db.models import Q
from django.http import HttpResponseRedirect, HttpResponseNotFound

def index(request):
    books = Book.objects.all()
    genres = Genre.objects.all()

    search_book = request.GET.get('search','')
    if search_book:
        books = Book.objects.filter(
            Q(title__icontains = search_book)|
            Q(author__icontains=search_book)
        )
    genre_filter = request.GET.get('genre', '')
    if genre_filter:
        books = books.filter(genre_id=genre_filter)

    return render(request, 'index.html', {
        'books':books,
        'genres':genres,
        'search_book':search_book,
        'genre_filter':genre_filter})

def create_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        isbn = request.POST.get('isbn')
        genre_id = request.POST.get('genre')

        if title and author and genre_id:
            book = Book.objects.create(
                title=title,
                author=author,
                genre_id=genre_id,
                isbn=isbn
            )
            return HttpResponseRedirect('/')
    genres = Genre.objects.all()
    return render(request,'create.html',{'genres':genres})

def edit_book(request, id):
    try:
        book = Book.objects.get(id=id)
        if request.method =='POST':
            book.title = request.POST.get('title')
            book.author = request.POST.get('author')
            book.isbn = request.POST.get('isbn')
            book.genre_id = request.POST.get('genre')
            book.save()
            return HttpResponseRedirect('/')
        else:
            genres = Genre.objects.all()
            return render(request, 'edit.html', {'book':book,'genres':genres})
    except Book.DoesNotExist:
        return HttpResponseNotFound("Книга не найдена")

def delete_book(request,id):
    try:
        book = Book.objects.get(id=id)
        book.delete()
        return HttpResponseRedirect('/')
    except Book.DoesNotExist:
        return HttpResponseNotFound("Книга не найдена")


