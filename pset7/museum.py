import requests

url = "https://api.artic.edu/api/v1/artworks/search"

search = input("What would you like to search? ")
min_year = int(input("What's the minimum year? "))
max_year = int(input("What's the maximum year? "))

headers = {

    "AIC-User-Agent": "museum-crawler (jyu12@berklee.edu)",
    "User-Agent": "museum-crawler (jyu12@berklee.edu)"

}

params = {

    'q': search,
    'fields': "title,artist_display,date_display,date_start",
    'limit': 100

}

response = requests.get("https://api.artic.edu/api/v1/artworks", params=params, headers=headers)

def format_and_print(data, min_year, max_year):

    art_data = data['data']

    for d in art_data:

        title = d['title']
        artist = d['artist_display']
        year = d['date_display']
        year_num = d['date_start']

        if year_num is not None and min_year <= year_num <= max_year:

            print(f"{title} is by {artist} which was displayed on {year}")

if response.status_code == 200:

    data = response.json()
    format_and_print(data, min_year, max_year)

else:

    print("Error retrieving data")