from django.shortcuts import render, redirect, get_object_or_404
from .models import Book


def book_list(request):
    books = Book.objects.all()
    return render(request,"books/list.html",{"books": books})

def create_book(request):
    if request.method=='POST':
        Book.objects.create(
            title=request.POST.get('title'),
            author=request.POST.get('author'),
            status=request.POST.get('status'),
            rating=request.POST.get('rating'),
            updated_at=request.POST.get('updated_at')
        )
        return redirect ('book_list')
    elif request.method=='GET':
        return render(request, 'books/list.html')

def update_book(request):
    pass


def delete_book(request):
    pass
# Create your views here.
