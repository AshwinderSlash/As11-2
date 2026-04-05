from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    date_added = models.DateTimeField(auto_now_add=True) # ฟิลด์ที่โจทย์ต้องการ

    def __str__(self):
        return self.name