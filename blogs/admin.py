from django.contrib import admin
from .models import Category , Blog

class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug' : ('title',)}
    list_display = ('title' , 'category__category_name', 'author__username', 'status', 'is_featured')
    search_fields = ('title', 'category__category_name', 'author__username', 'status')
    list_editable = ('is_featured',)
# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ("category_name", "created_at","updated_at")

admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)