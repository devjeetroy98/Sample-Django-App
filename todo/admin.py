from django.contrib import admin

# Register your models here.
from .models import Todo, Author

admin.site.register(Todo)
admin.site.register(Author)
