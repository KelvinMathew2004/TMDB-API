import json
import os
import requests
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())  # This is to load your API keys from .env

TMDB_TRENDING_PATH = 'trending/tv/day'
TMDB_SEARCH_API_REQUEST = f'https://api.themoviedb.org/3/{TMDB_TRENDING_PATH}?'

#def get_top_20_daily_trending_shows():
response = requests.get(
    TMDB_SEARCH_API_REQUEST,
    params={
        'api_key': os.getenv('TMDB_API_KEY')
    }
)
# Encodes response into a python json dictionary.
json_data = response.json()
print(json_data)

# Convert json_data to a formatted pretty
# json string that is easy for humans to read.
# Mouse over function to get definition of indent and sort_keys
pretty_json_data = json.dumps(json_data, indent=4, sort_keys=True)
print(pretty_json_data)

i = 1
print("""
<div style="display: flex; flex-direction: column; justify-content: center; align-items: center; margin: 20px;">
    <h2 style="font-family: Arial, sans-serif;">Trending Shows Today:</h2>
    <h4 style="font-family: Arial, sans-serif;">Top 20 by Popularity and Same Top 20 Re-ranked by Ratings</h4>
    <div style="display: flex; gap: 2rem;">
        <table border='1' cellspacing='0' cellpadding='5' style="font-family: Arial, sans-serif; border-collapse: collapse;">
            <tr>
                <th>#</th>
                <th>Name</th>
                <th>Popularity</th>
                <th>Media Vote Count</th>
            </tr>
""")

for show in json_data["results"]:
    print(f"            <tr><td>{i}</td><td>{show['name']}</td><td>{show['popularity']}</td><td>{show['vote_count']}</td></tr>")
    i += 1

print("         </table>")

daily_trending_tv_object = sorted(json_data["results"], key=lambda show: show['vote_average'], reverse=True)

i = 1
print("""
        <table border='1' cellspacing='0' cellpadding='5' style="font-family: Arial, sans-serif; border-collapse: collapse;">
            <tr>
                <th>#</th>
                <th>Name</th>
                <th>Rating</th>
            </tr>
""")

for show in daily_trending_tv_object:
    print(f"            <tr><td>{i}</td><td>{show['name']}</td><td>{show['vote_average']}</td></tr>")
    i += 1

print("""
        </table>
    </div>
</div>
""")