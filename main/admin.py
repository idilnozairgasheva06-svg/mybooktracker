from django.contrib import admin
from .models import Book

admin.site.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "status", "rating", "updated_at")
    search_fields = ("title", "author")
