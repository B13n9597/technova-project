from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Post, Comment, Contact

admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Contact)

