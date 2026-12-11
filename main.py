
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

print(f"Total UID: {len(uids)}")

for index, uid in enumerate(uids, start=1):

    params = {
        "uid": uid,
        "server_name": server_name,
        "key": api_key
    }

    print(f"\nMemproses UID {index}/{len(uids)}: {uid}")

    for attempt in range(1, 4):
        try:
            response = requests.get(
                url,
                params=params,
                headers=headers,
                timeout=(10, 60)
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

            break

        except requests.exceptions.RequestException as e:
            print(f"UID {uid} Attempt {attempt}/3 Error: {e}")

            if attempt < 3:
                print("Mencoba kembali dalam 5 detik...")
                time.sleep(5)
            else:
                print(f"UID {uid} gagal setelah 3 percobaan.")

        except ValueError as e:
            print(f"UID {uid} JSON Error: {e}")
            break

    time.sleep(300)

print("\nSemua UID selesai diproses.")
