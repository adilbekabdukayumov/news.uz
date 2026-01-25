from django.contrib import admin
from .models import Category, News, Favorite  # Favorite қосу, егер бұрын қосқан болсаңыз

admin.site.register(Category)
admin.site.register(News)
admin.site.register(Favorite)  # Опционально, чтобы видеть избранное в админке
