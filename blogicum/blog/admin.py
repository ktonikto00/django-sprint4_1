from django.contrib import admin

from .models import Category, Comment, Location, Post


@admin.action(description='Опубликовать выбранные записи')
def make_published(modeladmin, request, queryset):
    queryset.update(is_published=True)


@admin.action(description='Снять с публикации выбранные записи')
def make_unpublished(modeladmin, request, queryset):
    queryset.update(is_published=False)


class BasePublishedAdmin(admin.ModelAdmin):
    list_per_page = 10
    actions = (make_published, make_unpublished)


@admin.register(Category)
class CategoryAdmin(BasePublishedAdmin):
    list_display = ('title', 'slug', 'is_published', 'created_at')
    list_editable = ('is_published',)
    search_fields = ('title',)


@admin.register(Location)
class LocationAdmin(BasePublishedAdmin):
    list_display = ('name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(BasePublishedAdmin):
    list_display = (
        'title',
        'pub_date',
        'author',
        'category',
        'location',
        'is_published',
    )
    list_editable = ('is_published', 'category')
    search_fields = ('title', 'text')
    list_filter = ('is_published', 'category', 'location')


@admin.register(Comment)
class CommentAdmin(BasePublishedAdmin):
    list_display = ('text', 'post', 'author', 'created_at', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('text',)
    list_filter = ('is_published',)
