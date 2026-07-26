from django.shortcuts import render
import joblib
import numpy as np
from .models import Prediction

model = joblib.load("models/house_price_model.pkl")


def index(request):

    if request.method == "POST":

        area = int(request.POST["area"])
        bedrooms = int(request.POST["bedrooms"])
        bathrooms = int(request.POST["bathrooms"])
        stories = int(request.POST["stories"])
        parking = int(request.POST["parking"])

        mainroad = int(request.POST["mainroad"])
        guestroom = int(request.POST["guestroom"])
        basement = int(request.POST["basement"])
        hotwaterheating = int(request.POST["hotwaterheating"])
        airconditioning = int(request.POST["airconditioning"])
        prefarea = int(request.POST["prefarea"])
        furnishingstatus = int(request.POST["furnishingstatus"])

        features = np.array([[
            area,
            bedrooms,
            bathrooms,
            stories,
            mainroad,
            guestroom,
            basement,
            hotwaterheating,
            airconditioning,
            parking,
            prefarea,
            furnishingstatus
        ]])

        prediction = model.predict(features)[0]
        print("prediction",prediction)

        Prediction.objects.create(
            area=area,
            bedrooms=bedrooms,
            bathrooms=bathrooms,
            stories=stories,
            parking=parking,
            mainroad=mainroad,
            guestroom=guestroom,
            basement=basement,
            hotwaterheating=hotwaterheating,
            airconditioning=airconditioning,
            prefarea=prefarea,
            furnishingstatus=furnishingstatus,
            predicted_price=prediction
        )
        print("saved to database")

        prediction = round(prediction)
        prediction = f"{prediction:,}"
        print("prediction",prediction)
        #print(type(prediction))

        return render(
            request,
            "predictor/index.html",
            {
                "prediction": prediction
            }
        )

    return render(request, "predictor/index.html")


def history(request):

    predictions = Prediction.objects.all().order_by("-created_at")

    return render(
        request,
        "predictor/history.html",
        {
            "predictions": predictions
        }
    )
def about(request):

    return render(
        request,
        "predictor/about.html"
    )