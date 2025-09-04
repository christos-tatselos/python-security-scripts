import requests

def analyze_headers(url: str):
    try:
        response = requests.get(url)
        print(f"\n[+] Analyzing headers for {url}\n")
        for header, value in response.headers.items():
            print(f"{header}: {value}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Example: analyze headers of example.com
    analyze_headers("https://example.com")
