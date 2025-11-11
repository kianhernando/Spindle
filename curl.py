import requests

canvas_base = "<replace-with-canvas-link>"
token = "<replace-with-canvas-token>"
headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(f"{canvas_base}/api/v1/users/self", headers=headers)
if response.status_code == 200:
    user_info = response.json()
    print("USER INFORMATION: ")
    print("Name:", user_info.get("name"))
    print("Login ID:", user_info.get("login_id"))
    print("Avatar URL:", user_info.get("avatar_url"))
    print("\n")
else:
    print("Error:", response.status_code, response.text)
    print("\n")

response = requests.get(f"{canvas_base}/api/v1/courses?enrollment_state=active", headers=headers)
if response.status_code == 200:
    courses = response.json()
    print("CURRENT CLASS INFORMATION: ")
    for c in courses:
        print(f"{c['id']}: {c['name']} ({c['course_code']})")
    print("\n")
else:
    print("Error:", response.status_code, response.text)
    print("\n")

response = requests.get(f"{canvas_base}/api/v1/courses", headers=headers)
if response.status_code == 200:
    courses = response.json()
    print("PREVIOUS CLASS INFORMATION: ")
    for c in courses:
        if 'name' not in c:
            continue
        print(f"{c['id']}: {c['name']} ({c.get('course_code', 'No code')})")
    print("\n")
else:
    print("Error:", response.status_code, response.text)
    print("\n")

