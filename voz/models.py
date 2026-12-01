from django.db import models

class Voz(models.Model):
    ruido = models.CharField(max_length=255)
    comando = models.CharField(max_length=255)

    class Meta:
        db_table = 'voz'

    def __str__(self):
        return self.comando