import requests
import os
from dotenv import load_dotenv

load_dotenv()
key_rapidapi = os.getenv("RAPIDAPI_KEY")

HEADERS = {
        "x-rapidapi-key": key_rapidapi,
        "x-rapidapi-host": "sportscore1.p.rapidapi.com",
        "Content-Type": "application/json"
    }


def connection(querystring):
    url = "https://sportscore1.p.rapidapi.com/events/search"
    response = requests.post(url, headers=HEADERS, params=querystring)

    if response.status_code == 200:
        return response.json()
    return {}


def get_sections():
    url = "https://sportscore1.p.rapidapi.com/sections"
    response = requests.get(url, headers=HEADERS)
    return response.json()


def build_section_map():
    sections = get_sections()
    section_map = {}

    for sec in sections.get("data", []):
        sec_id = sec.get("id")

        name = (
            sec.get("name") or
            sec.get("title") or
            sec.get("name_translations", {}).get("en")
        )

        section_map[sec_id] = name

    return section_map

# query = {
#     "challenge_id": "663",
#     "venue_id": "6",
#     "referee_id": "26",
#     "league_id": "15",
#     "page": "1",
#     "away_team_id": "138",
#     "home_team_id": "6",
#     "status": "postponed",
#     "season_id": "1",
#     "date_start": "2026-04-01",
#     "date_end": "2026-04-26",
#     "sport_id": "1"
# }


