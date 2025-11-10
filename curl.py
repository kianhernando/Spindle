import requests

canvas_base = "[INSERT SCHOOL'S CANVAS URL]"
token = "[INSERT YOUR CANVAS ACCOUNT'S PERSONAL ACCESS TOKEN]"
headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(f"{canvas_base}/api/v1/users/self", headers=headers)
if response.status_code == 200:
    user_info = response.json()
    print("Name:", user_info.get("name"))
    print("Login ID:", user_info.get("login_id"))
    print("Avatar URL:", user_info.get("avatar_url"))
else:
    print("Error:", response.status_code, response.text)

response = requests.get(f"{canvas_base}/api/v1/courses?enrollment_state=active", headers=headers)

if response.status_code == 200:
    courses = response.json()
    for c in courses:
        print(f"{c['id']}: {c['name']} ({c['course_code']})")
else:
    print("Error:", response.status_code, response.text)
