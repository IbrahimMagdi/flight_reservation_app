# Flight Reservation App (Tkinter + SQLite)

## Run locally
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
# source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Build exe (Windows)
```bash
pyinstaller --onefile --name main --noconsole main.py
# The exe will be in dist/main.exe
```

## Database
- SQLite file: `flights.db` is created automatically on first run.
- Table: `reservations(id, name, flight_number, departure, destination, date, seat_number)`