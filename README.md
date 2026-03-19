# Telco Data & Billing API

Projekt który zbudowałem żeby pokazać jak można połączyć Pythona z bazą danych
i wystawić z tego REST API. Tematycznie nawiązuje do branży telekomunikacyjnej
— system analizuje zużycie danych internetowych przez klientów i wylicza
miesięczne rachunki na podstawie ich planu taryfowego.

## Co to robi?

Masz klientów, każdy ma przypisany plan taryfowy (np. Standard 50GB za 49.99 zł).
System zbiera logi sesji internetowych i na tej podstawie:
- pokazuje ile danych klient zużył w danym miesiącu
- wylicza rachunek — jeśli przekroczył limit, dolicza nadwyżkę

## Czego użyłem i dlaczego

**FastAPI** — wybrałem go zamiast Flask bo automatycznie generuje dokumentację
i wymusza type hints, co sprawia że kod jest czytelniejszy.

**SQLAlchemy ORM** — zamiast pisać surowy SQL opisuję tabele jako klasy Pythona.
Łatwiej to czytać, łatwiej utrzymać, i w razie potrzeby mogę podmienić SQLite
na PostgreSQL bez przepisywania logiki.

**SQLite** — na potrzeby projektu w zupełności wystarczy, zero konfiguracji.

**Faker** — do generowania realistycznych danych testowych (polskie imiona, emaile).

## Jak uruchomić lokalnie
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python scripts/seed_data.py
uvicorn app.main:app --reload
```

Po uruchomieniu wejdź na `http://127.0.0.1:8000/docs` — tam jest interaktywna
dokumentacja gdzie możesz od razu testować endpointy bez żadnych dodatkowych narzędzi.

## Struktura projektu
```
telco-billing-api/
├── app/
│   ├── routers/        # endpointy HTTP
│   ├── models.py       # tabele bazy danych (SQLAlchemy)
│   ├── schemas.py      # walidacja danych API (Pydantic)
│   ├── crud.py         # logika biznesowa
│   └── database.py     # konfiguracja połączenia z bazą
├── scripts/
│   └── seed_data.py    # skrypt generujący dane testowe
└── requirements.txt
```

## API

Trzy endpointy — możesz je przetestować przez Swagger UI pod `/docs`:

- dane klienta: `/customers/{id}`
- zużycie danych w miesiącu: `/billing/{id}/usage?year=2026&month=1`  
- wyliczony rachunek: `/billing/{id}/bill?year=2026&month=1`