import requests

def test_public_groups():
    url = "http://localhost:8000/groups/list"
    try:
        res = requests.get(url)
        print(f"Status Code: {res.status_code}")
        if res.status_code == 200:
            groups = res.json()
            print(f"Groups: {groups}")
        else:
            print(f"Error: {res.text}")
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    test_public_groups()
