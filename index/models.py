from django.db import models

class NewsCategory(models.Model):
    category_name = models.CharField(max_length=100)
    added_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category_name


class News(models.Model):
    news_name = models.CharField(max_length=100)
    news_des = models.TextField()
    news_photo = models.ImageField(upload_to='media/images/')
    news_video = models.FileField(upload_to='media/videos/', blank=True, null=True)
    category = models.ForeignKey(NewsCategory, on_delete=models.CASCADE)
    added_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.news_name
