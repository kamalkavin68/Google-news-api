# Google News RSS Client

A Python client for fetching and displaying news articles from Google News RSS feeds, with support for topics, locations, and advanced search queries.

## Features

- Fetch top headlines, topic-based, or location-based news.
- Search news with advanced filters (title, site, date, etc.).
- Colorful, nicely formatted terminal output.
- Simple, extensible codebase.

## Project Structure

```
main.py
requirements.txt
models/
    __init__.py
    news_article.py
news_client/
    __init__.py
    client.py
    config.py
    enums.py
utils/
    __init__.py
    parser.py
```

## Installation

1. Clone the repository:

    ```sh
    git clone https://github.com/kamalkavin68/Google-news-api.git
    cd google-news-api
    ```

2. Install dependencies:

    ```sh
    pip install -r requirements.txt
    ```

## Usage

Run the main script to fetch and display news articles:

```sh
python main.py
```

You can customize the query and filters in [`main.py`](main.py).

## Example Output

```
┌───────────────────────────────────────────────────────────────────────────────┐
│ 📰 ARTICLE #1                                                                 │
├───────────────────────────────────────────────────────────────────────────────┤
│ 🕒 Published : 2024-06-10 12:34:56                                            |
│ 📌 Source    : The Economic Times                                             │
│ 🌐 Source URL: https://economictimes.indiatimes.com                           │
│ 📖 Title     : Canara Bank stock surges after strong Q4 results               │
│    ...                                                                        |
│ 🔗 Link      : https://news.google.com/articles/xyz                           │
├───────────────────────────────────────────────────────────────────────────────┤
│ 📝 Summary   : Canara Bank shares rose sharply after the company reported ... │
└───────────────────────────────────────────────────────────────────────────────┘
```

## Configuration

- Default language and country can be changed in [`news_client/config.py`](news_client/config.py).
- Supported topics are defined in [`news_client/enums.py`](news_client/enums.py).

## Extending

- Add new models in [`models/`](models/).
- Add utility functions in [`utils/`](utils/).
- Extend the client in [`news_client/client.py`](news_client/client.py).

## License

MIT License

---

*This project uses the Google News RSS feed and is not affiliated