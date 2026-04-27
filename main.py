from SportScore_API import connection

# query_football = {
#     "date_start": "2026-04-27",
#     "date_end": "2026-04-27",
#     "sport_id": "1"
# }
# dane_json = connection(query_football)
#
# matches = dane_json.get("data", [])
#
# if not matches:
#     print("Nie znaleziono żadnych meczów na dzisiaj.")
# else:
#     print(f"Znaleziono {len(matches)} meczów. Oto one:\n")
#
#     # Wyświetlamy ładnie sformatowane wyniki
#     for match in matches:
#         host = (match.get("home_team") or {}).get("name", "Nieznany")
#         guest = (match.get("away_team") or {}).get("name", "Nieznany")
#         status = match.get("status", "Brak")
#         home_score = (match.get("home_score") or {}).get("current", "-")
#         away_score = (match.get("away_score") or {}).get("current", "-")
#
#         # Możemy dodać warunek: jeśli wynik to None (API zwraca null), zamieńmy go na "-"
#         if home_score is None: home_score = "-"
#         if away_score is None: away_score = "-"
#
#         # Wyświetlamy wszystko w jednej czytelnej linijce
#         print(f"{host} {home_score}:{away_score} {guest} | Status: {status}")



query_league = {
    "league_id": "1",
}
print(connection(query_league))
