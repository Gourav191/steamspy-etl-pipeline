# SteamSpy ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that extracts Steam game information from the SteamSpy API, transforms the data into a normalized format, and loads it into a PostgreSQL database.

---

## Features

- Extracts game data from the SteamSpy API
- Retrieves detailed information for every game
- Cleans and transforms raw API responses
- Loads data into a normalized PostgreSQL schema
- Uses transactions to maintain database integrity
- Prevents duplicate dimension records using lookup tables
- Logs extraction and loading progress
- Modular ETL architecture

---

## Tech Stack

- Python 3
- PostgreSQL
- psycopg3
- Requests
- SteamSpy API

---

## Project Structure

```
.
│   .env
│   README.md
│   requirements.txt
│   schema.sql
│
├── input/
├── logs/
├── reports/
└── src/
    │   config.py
    │   db.py
    │   extract.py
    │   load.py
    │   logger.py
    │   main.py
    │   transform.py
    │
    └── models/
            transformed_game.py
```

---

## Database Schema

The project uses a normalized relational database.

### Main Tables

- Games
- Game_Snapshots

### Dimension Tables

- Genres
- Developers
- Publishers
- Languages
- Tags

### Junction Tables

- Game_Genres
- Game_Developers
- Game_Publishers
- Game_Languages
- Game_Tags

The schema supports:

- Many-to-many relationships
- Historical game snapshots
- Referential integrity using foreign keys

---

## ETL Workflow

```
SteamSpy API
      │
      ▼
Extract
      │
      ▼
Transform
      │
      ▼
Load
      │
      ▼
PostgreSQL
```

### 1. Extract

The pipeline retrieves:

- A page of Steam applications
- Detailed information for each application

using the SteamSpy API.

### 2. Transform

The raw API response is converted into a structured object containing:

- Game information
- Snapshot information
- Genres
- Developers
- Publishers
- Languages
- Tags

Data cleaning includes:

- Owner range parsing
- Price conversion
- Free/Paid detection
- Tag extraction
- String normalization

### 3. Load

The transformed data is inserted into PostgreSQL.

The loader:

- Inserts the game
- Inserts a snapshot
- Creates dimension records if necessary
- Populates all junction tables
- Uses transactions to ensure consistency

---

## Logging

The pipeline records progress in the `logs/` directory.

Logs include:

- Current page being processed
- Progress every 100 games
- Exceptions with stack traces

Example:

```
INFO Processing page 0
INFO Processed 100 games
INFO Processed 200 games
...
```

---

## Configuration

Create a `.env` file containing:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password

STEAM_SPY_API_URL=https://steamspy.com/api.php
```

---

## Installation

Clone the repository.

Create a virtual environment.

Install dependencies.

```bash
pip install -r requirements.txt
```

Create the PostgreSQL database.

Run the schema.

```sql
\i schema.sql
```

Configure the `.env` file.

Run the ETL pipeline.

```bash
python -m src.main
```

---

## Future Improvements

- Incremental loading
- Resume processing from the last successful page
- Parallel API requests
- Batch inserts for improved performance
- Unit and integration tests
- Docker support
- Scheduling using Apache Airflow or cron

---

## Learning Outcomes

This project demonstrates practical experience with:

- ETL pipeline design
- REST API integration
- Data transformation
- Database normalization
- PostgreSQL
- Transaction management
- Error handling
- Logging
- Modular Python application design
