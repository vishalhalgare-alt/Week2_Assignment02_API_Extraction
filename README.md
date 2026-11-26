# Assignment 02: REST API and JSON Data Extraction

## Objective
To understand REST APIs, send HTTP requests, inspect JSON responses, convert JSON data into a Pandas DataFrame, and export the data into CSV format.

## Tools and Technologies
- Python 3.14
- Requests
- Pandas
- JSON
- JSONPlaceholder Public API
- Visual Studio Code

## API Used
https://jsonplaceholder.typicode.com/posts

## Tasks Completed

1. Sent GET requests using different userId query parameters.
2. Retrieved JSON data from the public API.
3. Inspected API response status codes and records.
4. Converted JSON records into a Pandas DataFrame.
5. Exported the extracted data into a CSV file.
6. Sent a POST request with sample JSON data.
7. Checked HTTP response codes.

## Results

| Test | Result |
|---|---|
| GET request | 200 OK |
| Records retrieved | 10 |
| DataFrame dimensions | 10 rows × 4 columns |
| CSV export | Successful |
| POST request | 201 Created |
| Generated test post ID | 101 |

## Output File
`data/api_posts.csv`

## Learning Outcome
Learned how Python communicates with REST APIs, processes JSON responses, handles HTTP status codes, and exports structured data into CSV format.

## Note
JSONPlaceholder is a public testing API. POST requests return simulated creation responses and do not permanently store the submitted data.