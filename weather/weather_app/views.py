
import requests
from django.shortcuts import render

def home(request):
    weather = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")

        api_key = "47559dc98821407b9b873638262011"

        url = "https://api.weatherapi.com/v1/current.json"

        params = {
            "key": api_key,
            "q": city
        }

        try:
            response = requests.get(url, params=params, timeout=10)

            if response.status_code == 200:
                weather = response.json()
            else:
                error = "City not found!"

        except requests.RequestException:
            error = "Unable to connect to weather API."

    return render(request, "index.html", {
        "weather": weather,
        "error": error
    })