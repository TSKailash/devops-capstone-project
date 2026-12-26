231001082 - Kailash T S - Devops capstone project

Initial setup
1. Create project directory
   ```
   mkdir devops-final
   ```
2. Create starter files
   ```
   touch app.py requirements.txt
   ```
3. Add the contents of app.py
   
```
import os
from flask import Flask

app = Flask(__name__)

DATA_FILE = os.path.join(os.getenv("DATA_DIR", "/data"), "visits.txt")

@app.route("/")
def hello():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    count = 0

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            count = int(f.read() or 0)

    count += 1

    with open(DATA_FILE, "w") as f:
        f.write(str(count))

    greeting = os.getenv("GREETING", "Hello from Python")

    return f"{greeting}! Visits: {count}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```
4. Add requirements.txt
```
flask
```
<img width="1505" height="436" alt="image" src="https://github.com/user-attachments/assets/03bc2636-ac60-4880-a73c-e466111b3905" />
<img width="1918" height="663" alt="image" src="https://github.com/user-attachments/assets/19f37b9a-76a4-4f34-b528-aaacdf910ee6" />
<img width="1918" height="52" alt="image" src="https://github.com/user-attachments/assets/5ad9466a-5cd3-4b94-abb8-94bc591cadb7" />

Question 1:
1. Backlog screenshot with 5 user stories
   <img width="1918" height="908" alt="image" src="https://github.com/user-attachments/assets/e4bcb32a-8428-47e8-bbad-8570308e10c2" />

2. Board screenshot before completion
   <img width="1918" height="886" alt="image" src="https://github.com/user-attachments/assets/888ca3b8-d33e-4348-8f8b-80bddbf9631d" />

3. Board screenshot after completion
   <img width="1918" height="896" alt="image" src="https://github.com/user-attachments/assets/377d62a4-9a28-4203-a7d0-0bdb893caa6a" />

   
