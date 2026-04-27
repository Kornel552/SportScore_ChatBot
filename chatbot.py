from groq import Groq
from SportScore_API import connection, build_section_map
from datetime import datetime
import time
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SPORTS = {
    1: "Piłka nożna",
    2: "Tenis",
    3: "Koszykówka",
    4: "Hokej na lodzie",
    5: "Siatkówka",
    6: "Piłka ręczna"
}

today = datetime.now().strftime("%Y-%m-%d")
context_data = ""

print("Pobieram dane o dzisiejszych meczach z API...")

# 🔥 pobieramy kraje tylko raz
section_map = build_section_map()

for sport_id, sport_name in SPORTS.items():
    print(f"Sprawdzam: {sport_name}...")

    query = {
        "date_start": today,
        "date_end": today,
        "sport_id": str(sport_id)
    }

    dane_json = connection(query)

    matches = dane_json.get("data", []) if isinstance(dane_json, dict) else []

    if matches:
        context_data += f"\n=========================\n"
        context_data += f"      {sport_name.upper()}\n"
        context_data += f"=========================\n"

        leagues_dict = {}

        for match in matches:
            league_info = match.get("league") or {}

            # --- nazwa ligi ---
            league_name = (
                league_info.get("name") or
                league_info.get("title") or
                league_info.get("name_translations", {}).get("en") or
                "Inne rozgrywki"
            )

            section_id = league_info.get("section_id")
            country = section_map.get(section_id)

            if country:
                league_name = f"{league_name} ({country})"

            # --- dane meczu ---
            host = (match.get("home_team") or {}).get("name", "Nieznany")
            guest = (match.get("away_team") or {}).get("name", "Nieznany")
            status = match.get("status", "Brak")
            home_score = (match.get("home_score") or {}).get("current", "-")
            away_score = (match.get("away_score") or {}).get("current", "-")

            if home_score is None: home_score = "-"
            if away_score is None: away_score = "-"

            match_text = f"  - {host} {home_score}:{away_score} {guest} (Status: {status})"

            # --- grupowanie ---
            if league_name not in leagues_dict:
                leagues_dict[league_name] = []
            leagues_dict[league_name].append(match_text)

        # --- zapis ---
        for l_name, l_matches in leagues_dict.items():
            context_data += f"\n--- LIGA: {l_name} ---\n"
            context_data += "\n".join(l_matches) + "\n"

    time.sleep(0.5)


if not context_data.strip():
    context_data = "Dzisiaj nie ma żadnych meczów w obserwowanych dyscyplinach."


print("\n--- Chatbot Sportowy (Groq) Gotowy! Napisz 'wyjdź' aby zakończyć. ---")


# --- chatbot loop ---
while True:
    user_input = input("\nTy: ")
    if user_input.lower() in ['wyjdź', 'exit', 'quit']:
        break

    system_prompt = f"""
    Jesteś ekspertem sportowym i asystentem AI. Odpowiadaj na pytania użytkownika 
    TYLKO na podstawie poniższych danych o dzisiejszych wydarzeniach sportowych.
    Jeśli użytkownik pyta o coś, czego nie ma w danych, powiedz, że nie masz o tym informacji.
    Odpowiadaj zwięźle i naturalnie po polsku.

    DANE O MECZACH:
    {context_data}
    """

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ],
        model="llama-3.1-8b-instant",
        temperature=0.3
    )

    print(f"Bot: {chat_completion.choices[0].message.content}")