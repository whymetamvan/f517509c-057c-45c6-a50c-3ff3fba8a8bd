
import requests

url = "https://fflikee-peach.vercel.app/nmcdx&like"

params = {
    "uid": "279804426",
    "server_name": "BD",
    "key": "LCXNR"
}

headers = {
    "accept": "*/*",
    "referer": "https://fflikee-peach.vercel.app/",
    "user-agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        params=params,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()
    data = response.json()

    result = {
        "UID": data.get("UID"),
        "PlayerNickname": data.get("PlayerNickname"),
        "LikesGivenByAPI": data.get("LikesGivenByAPI"),
        "LikesbeforeCommand": data.get("LikesbeforeCommand"),
        "LikesafterCommand": data.get("LikesafterCommand")
    }

    for key, value in result.items():
        print(f"{key}: {value}")

except requests.exceptions.RequestException as e:
    print(f"Request Error: {e}")

except ValueError:
    print("Response bukan JSON yang valid.")
