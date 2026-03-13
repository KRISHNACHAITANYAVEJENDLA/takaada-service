import requests
from tenacity import retry, stop_after_attempt, wait_fixed

BASE_URL = "https://api.example.com"

@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def fetch(endpoint):
    response = requests.get(f"{BASE_URL}/{endpoint}", timeout=10)
    response.raise_for_status()
    return response.json()

def fetch_customers():
    return fetch("customers")

def fetch_invoices():
    return fetch("invoices")

def fetch_payments():
    return fetch("payments")