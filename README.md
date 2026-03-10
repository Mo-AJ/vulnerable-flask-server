# SQL Injection Demo — Flask Server

Two versions of the same Flask app to demonstrate SQL injection: one vulnerable, one safe.

**FOR EDUCATIONAL USE ONLY — DO NOT DEPLOY TO PRODUCTION OR PUBLIC NETWORKS.**

## Setup

```bash
# 1. Install Python 3 (if not already installed)
# macOS: brew install python3
# Ubuntu: sudo apt install python3 python3-pip python3-venv

# 2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Running

**Vulnerable version** (uses string formatting — injectable):
```bash
python app.py
```

**Safe version** (uses parameterized queries — not injectable):
```bash
python app_safe.py
```

Both start on `http://0.0.0.0:5000` so only run one at a time.

## Usage

- Index page: `http://<server-ip>:5000/`
- Search users: `http://<server-ip>:5000/search?name=alice`

## Seeded Data

Both versions seed the same data:

| id | name    | email              | password    |
|----|---------|--------------------|-------------|
| 1  | alice   | alice@example.com  | password123 |
| 2  | bob     | bob@example.com    | hunter2     |
| 3  | charlie | charlie@example.com| qwerty      |
| 4  | diana   | diana@example.com  | letmein     |
| 5  | eve     | eve@example.com    | trustno1    |

## Demo: SQL Injection Attack

Try this on both versions to see the difference:

**Dump all users:**
```
/search?name=' OR '1'='1
```

**Drop the table:**
```
/search?name='; DROP TABLE users; --
```

- On `app.py` (vulnerable) — these attacks work
- On `app_safe.py` (safe) — these return empty results, no damage

## Finding Your Server IP

```bash
# macOS
ipconfig getifaddr en0

# Linux
hostname -I
```

Then the other device can reach the server at that IP on port 5000.
