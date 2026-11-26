
import requests
import pandas as pd
import os

# 1. API Configuration
API_URL = "https://jsonplaceholder.typicode.com/posts"
PARAMS = {"userId": 2}

# 2. API Request
try:
    response = requests.get(
        API_URL,
        params=PARAMS,
        timeout=30
    )

    # 3. Check HTTP Status
    print("Status Code:", response.status_code)

    response.raise_for_status()

    # 4. Convert JSON Response
    data = response.json()

    print("Total Records:", len(data))
    print("First Record:", data[0])

    # 5. Convert JSON to DataFrame
    df = pd.DataFrame(data)

    # 6. Data Inspection
    print("\nDataset Shape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nFirst 5 Rows:")
    print(df.head())

    # 7. Data Cleaning
    df["body"] = df["body"].str.replace(
        "\n", " ", regex=False
    )

    # 8. Export CSV
    os.makedirs("data", exist_ok=True)

    output_path = "data/api_posts.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8"
    )

    print("\nCSV Export Successful!")
    print("File Location:", output_path)

except requests.exceptions.Timeout:
    print("Error: API request timed out.")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)

except (ValueError, KeyError, IndexError) as error:
    print("Data Processing Error:", error)



# POST Request Testing

post_url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "Bluestock API Testing",
    "body": "Learning REST API and JSON",
    "userId": 1
}

post_response = requests.post(
    post_url,
    json=new_post,
    timeout=30
)

print("\nPOST STATUS:", post_response.status_code)
print("POST RESPONSE:", post_response.json())

# HTTP Status Code Testing

print("\n--- API STATUS CODE TESTING ---")

if response.status_code == 200:
    print("GET Request: Success")

if post_response.status_code == 201:
    print("POST Request: Resource Created")

if response.status_code >= 400:
    print("GET Request: Error")
