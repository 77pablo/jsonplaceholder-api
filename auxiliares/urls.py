"""URLs de los recursos de JSONPlaceholder."""

BASE_URL = "https://jsonplaceholder.typicode.com"

RECURSOS = ("posts", "comments", "albums", "photos", "todos", "users")

URLS = {recurso: f"{BASE_URL}/{recurso}" for recurso in RECURSOS}
