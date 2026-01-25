from django.contrib.auth.models import User
from django.db import models

class Category(models.Model):
    category_name = models.CharField(max_length=100)

class News(models.Model):
    news_name = models.CharField(max_length=200)
    news_des = models.TextField()
    news_photo = models.ImageField(upload_to='news_photos/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    added_date = models.DateTimeField(auto_now_add=True)

# ✅ Новый класс: Избранное
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    news = models.ForeignKey(News, on_delete=models.CASCADE)
    added_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'news')  # Чтобы один пользователь не мог добавить один и тот же пост дважды

    def __str__(self):
        return f"{self.user.username} -> {self.news.news_name}"
