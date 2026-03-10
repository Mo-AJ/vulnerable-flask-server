# Smart Door Lock — SQL Injection Demo

An IoT smart door lock server with two versions: one vulnerable to SQL injection, one safe. Demonstrates how an attacker can bypass login and unlock a door without knowing any credentials.

**FOR EDUCATIONAL USE ONLY.**

## Setup

```bash
git clone https://github.com/Mo-AJ/vulnerable-flask-server.git
cd vulnerable-flask-server

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running

Only run one at a time (both use port 9847).

**Vulnerable version:**
```bash
python app.py
```

**Safe version:**
```bash
python app_safe.py
```

Server runs on `http://0.0.0.0:9847` — accessible from any device on the same network.

## Users

| Username | Password   |
|----------|------------|
| Huda     | huda123    |
| Zainab   | zainab123  |
| AJ       | aj123      |

## Testing with curl

### Vulnerable server (`python app.py`)

**Legit login — door unlocks:**
```bash
curl -X POST http://localhost:9847 -d "username=AJ&password=aj123"
```

**SQL injection — door unlocks without real credentials:**
```bash
curl -X POST http://localhost:9847 -d "username=' OR '1'='1' --&password=whatever"
```

### Safe server (`python app_safe.py`)

**Legit login — door unlocks:**
```bash
curl -X POST http://localhost:9847 -d "username=AJ&password=aj123"
```

**SQL injection — blocked, door stays locked:**
```bash
curl -X POST http://localhost:9847 -d "username=' OR '1'='1' --&password=whatever"
```

### From another device

Replace `localhost` with the server's IP:
```bash
curl -X POST http://<server-ip>:9847 -d "username=' OR '1'='1' --&password=whatever"
```

## Find Your Server IP

```bash
# macOS
ipconfig getifaddr en0

# Linux
hostname -I
```
