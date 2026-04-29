import urllib.request
import base64

diagram = """erDiagram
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

encoded = base64.urlsafe_b64encode(diagram.encode('utf-8')).decode('utf-8')
# Remove padding as mermaid.ink sometimes fails with it, though usually standard urlsafe is fine
encoded = encoded.replace("=", "")
url = f"https://mermaid.ink/img/pako:{encoded}"

# Wait, mermaid.ink doesn't use pako compression by default for base64 URLs unless using its editor format.
# A simpler format for mermaid.ink is base64 dictionary:
import json
payload = {"code": diagram, "mermaid": {"theme": "default"}}
encoded_json = base64.urlsafe_b64encode(json.dumps(payload).encode('utf-8')).decode('utf-8')
url_json = f"https://mermaid.ink/img/{encoded_json}?type=png"

print(f"Fetching from: {url_json}")

req = urllib.request.Request(url_json, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response, open('d:/Project-Engineering-997fde356f8bff171f6ac7a560b4b080b4259d34/Milestone-03/Debug a Broken ER Diagram/submission/corrected-erd.png', 'wb') as out_file:
        data = response.read()
        out_file.write(data)
        print("Successfully generated PNG using mermaid.ink")
except Exception as e:
    print(f"Error: {e}")
