from django.contrib import admin

# Register your models here.
from .models import HoloUser

class HoloUserAdmin(admin.ModelAdmin):

    # Djangoの管理ページに表示されるものを設定
    list_display = ('id', 'username')

    list_display_links = ('id', 'username')

admin.site.register(HoloUser, HoloUserAdmin)
