from dataclasses import dataclass
from datetime import datetime

@dataclass
class Source:
    name: str
    url: str

@dataclass
class NewsArticle:
    title: str
    link: str
    published_date: datetime
    source: Source
    description: str
