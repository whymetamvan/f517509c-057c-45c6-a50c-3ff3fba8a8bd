import requests
import time

url = "https://fflikee-peach.vercel.app/nmcdx&like"

headers = {
    "accept": "*/*",
    "referer": "https://fflikee-peach.vercel.app/",
    "user-agent": "Mozilla/5.0"
}

server_name = "BD"
api_key = "LCXNR"

# Membaca UID dari sep.txt
with open("sep.txt", "r") as file:
    uids = [line.strip() for line in file if line.strip()]

for uid in uids:
    params = {
        "uid": uid,
        "server_name": server_name,
        "key": api_key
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

        print("\n==============================")
        print(f"UID: {data.get('UID', uid)}")
        print(f"PlayerNickname: {data.get('PlayerNickname')}")
        print(f"LikesGivenByAPI: {data.get('LikesGivenByAPI')}")
        print(f"LikesbeforeCommand: {data.get('LikesbeforeCommand')}")
        print(f"LikesafterCommand: {data.get('LikesafterCommand')}")
        print("==============================")

    except Exception as e:
        print(f"\nUID {uid} Error: {e}")

    time.sleep(1)
