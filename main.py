import requests
response = requests.get("https://api.github.com/users/Nella1a/repos")
my_projects = response.json()


for project in my_projects:
  print(f"project name: {project.get('name')}\nproject url: {project.get('html_url')}\n")
