import os
import requests

# Path to your main folder
#main_folder = "F:\Anime"
main_folder = "E:\ANIME"

# Function to fetch anime cover from AniList
def search_mal_cover(title):
    url = f"https://api.jikan.moe/v4/anime?q={title}&limit=1"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data["data"]:
            return data["data"][0]["images"]["jpg"]["large_image_url"]
    return None

# Loop through each folder
for folder in os.listdir(main_folder):
    folder_path = os.path.join(main_folder, folder)
    if os.path.isdir(folder_path):
        print(f"Searching cover for: {folder}")
        image_url = search_mal_cover(folder)
        if image_url:
            img_data = requests.get(image_url).content
            with open(os.path.join(folder_path, "cover.jpg"), "wb") as f:
                f.write(img_data)
            print(f"✅ Saved cover for: {folder}")
        else:
            print(f"❌ Not found: {folder}")
