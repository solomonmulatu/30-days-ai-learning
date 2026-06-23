import requests
def get_device():
    url = "https://api.adviceslip.com/advice"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        device=data["slip"]["advice"]
        print(f"The device is {device}")
    except requests.exceptions.RequestException as e:
        print(f"The error is {e}")


get_device()