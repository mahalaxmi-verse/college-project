from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Course, Contact


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'duration',
        'fees',
        'created_at',
    )

    search_fields = ('name',)

    list_filter = ('duration',)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'subject',
        'created_at',
    )

    search_fields = (
        'name',
        'email',
        'subject',
    )

    list_filter = ('created_at',)
