from django.db import models


class Prediction(models.Model):

    area = models.IntegerField()

    bedrooms = models.IntegerField()

    bathrooms = models.IntegerField()

    stories = models.IntegerField()

    parking = models.IntegerField()

    mainroad = models.IntegerField()

    guestroom = models.IntegerField()

    basement = models.IntegerField()

    hotwaterheating = models.IntegerField()

    airconditioning = models.IntegerField()

    prefarea = models.IntegerField()

    furnishingstatus = models.IntegerField()

    predicted_price = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction {self.id}"