from django.db import models

# Create your models here.
class NewsCategory(models.Model):
    category_name = models.CharField(max_length=100)
    added_date = models.DateTimeField(auto_now_add=True)

class News(models.Model):
    news_name = models.CharField(max_length=100)
    news_des = models.TextField()
    news_photo = models.ImageField(upload_to='media')
    news_video = models.ImageField(upload_to='media')
    category_name = models.ForeignKey(NewsCategory,on_delete=models.CASCADE)
    added_date = models.DateTimeField(auto_now_add=True)
