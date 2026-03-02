from django.db import models

class Category(models.Model):
    name = models.CharField("Название категории", max_length=100)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField("Заголовок поста", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    image_url = models.CharField("URL фото", max_length=500)
    content = models.TextField("Описание поста")
    created_at = models.DateTimeField("Дата и время публикации", auto_now_add=True)

    def __str__(self):
        return self.title

class Adv(models.Model):
    name = models.CharField("Название компании", max_length=255, default="Company name")
    image_url = models.CharField("URl фото", max_length=500)

    def __str__(self):
        return self.name