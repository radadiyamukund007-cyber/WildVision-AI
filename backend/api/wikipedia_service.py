import requests

HEADERS = {
    "User-Agent": "WildVisionAI/1.0 (radadiyamukund007@gmail.com)"
}


def get_animal_info(animal_name):
    animal_name = animal_name.replace("_", " ")

    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{animal_name}"

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            return {
                "title": animal_name,
                "summary": "Information not found.",
                "url": ""
            }

        data = response.json()

        return {
            "title": data.get("title", animal_name),
            "summary": data.get("extract", "No summary available."),
            "url": data.get("content_urls", {})
                     .get("desktop", {})
                     .get("page", "")
        }

    except Exception as e:
        return {
            "title": animal_name,
            "summary": str(e),
            "url": ""
        }