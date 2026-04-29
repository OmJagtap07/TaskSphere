import urllib.request
import base64
import json
import zlib

diagram = """
erDiagram
    Users ||--o{ Projects : "Owns"
    Users ||--o{ Tasks : "Assigned To"
    Users ||--o{ UserProjects : "Member Of"
    Projects ||--o{ Tasks : "Contains"
    Projects ||--o{ UserProjects : "Has Member"

    Users {
        int user_id PK
        varchar name
        varchar email
    }
    Projects {
        int project_id PK
        varchar project_name
        int owner_id FK
    }
    Tasks {
        int task_id PK
        varchar task_name
        int project_id FK
        int assigned_user_id FK
        varchar status
    }
    UserProjects {
        int user_id PK,FK
        int project_id PK,FK
    }
"""

def generate_kroki_url(diagram):
    # Kroki URL generation from python
    compressed = zlib.compress(diagram.encode('utf-8'))
    # Kroki uses base64 url-safe
    encoded = base64.urlsafe_b64encode(compressed).decode('utf-8')
    return f"https://kroki.io/mermaid/png/{encoded}"

url = generate_kroki_url(diagram)
print(f"Fetching from: {url}")

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response, open('d:/Project-Engineering-997fde356f8bff171f6ac7a560b4b080b4259d34/Milestone-03/Debug a Broken ER Diagram/submission/corrected-erd.png', 'wb') as out_file:
        data = response.read()
        out_file.write(data)
        print("Successfully generated PNG")
except Exception as e:
    print(f"Error: {e}")

