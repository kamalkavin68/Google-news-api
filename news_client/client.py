import requests
import xml.etree.ElementTree as ET
from urllib.parse import quote_plus, urlencode
from datetime import datetime
from typing import List, Optional, Union, Literal

from models.news_article import NewsArticle, Source
from news_client.enums import NewsTopic
from news_client.config import DEFAULT_LANGUAGE, DEFAULT_COUNTRY, HEADERS, ALL_LANGUAGES, ALL_COUNTRIES, SOURCE_BASE_URL


class GoogleNewsRSS:
    BASE_URL = SOURCE_BASE_URL

    def __init__(self, language: Optional[ALL_LANGUAGES] = DEFAULT_LANGUAGE, country: Optional[ALL_COUNTRIES] = DEFAULT_COUNTRY):
        self.language = language
        self.country = country
        self.ceid = f"{country}:{language.split('-')[0]}"
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def _get_base_params(self):
        return {
            'hl': self.language,
            'gl': self.country,
            'ceid': self.ceid
        }

    def _parse_article(self, item: ET.Element) -> NewsArticle:
        title = item.findtext('title', default='')
        link = item.findtext('link', default='')
        pub_date_str = item.findtext('pubDate', default='')
        description = item.findtext('description', default='')

        source_element = item.find('source')
        source_text = source_element.text if source_element is not None else ''
        source_url = source_element.attrib.get('url') if source_element is not None else ''

        try:
            pub_date = datetime.strptime(pub_date_str, '%a, %d %b %Y %H:%M:%S %Z')
        except Exception:
            pub_date = datetime.now()

        return NewsArticle(
            title=title,
            link=link,
            published_date=pub_date,
            source= Source(name=source_text, url=source_url),
            description=description
        )


    def _fetch_feed(self, url: str) -> List[NewsArticle]:
        response = self.session.get(url)
        response.raise_for_status()
        root = ET.fromstring(response.content)
        channel = root.find('channel')
        items = channel.findall('item') if channel is not None else []
        return [self._parse_article(item) for item in items]

    def get_top_headlines(self) -> List[NewsArticle]:
        url = f"{self.BASE_URL}?{urlencode(self._get_base_params())}"
        return self._fetch_feed(url)

    def get_topic_headlines(self, topic: Union[NewsTopic, str]) -> List[NewsArticle]:
        if isinstance(topic, str):
            topic = NewsTopic(topic.upper())
        url = f"{self.BASE_URL}/headlines/section/topic/{topic.value}?{urlencode(self._get_base_params())}"
        return self._fetch_feed(url)

    def get_location_headlines(self, location: str) -> List[NewsArticle]:
        url = f"{self.BASE_URL}/headlines/section/geo/{quote_plus(location)}?{urlencode(self._get_base_params())}"
        return self._fetch_feed(url)

    def search_news(
        self,
        query: str,
        intitle: bool = False,
        time_range: Optional[Literal["h", "d", "w", "m", "y"]] = None,
        sort_by: Optional[Literal["date", "relevance"]] = None,
        exact_phrase: Optional[str] = None,
        site: Optional[str] = None,
        exclude_terms: Optional[List[str]] = None
    ) -> List[NewsArticle]:
        search_query = query
        if intitle:
            search_query = f"intitle:{search_query}"
        if exact_phrase:
            search_query += f' "{exact_phrase}"'
        if site:
            search_query += f' site:{site}'
        if exclude_terms:
            search_query += ' ' + ' '.join(f'-{term}' for term in exclude_terms)
        if time_range:
            search_query += f' when:{time_range}'

        params = self._get_base_params()
        params['q'] = search_query
        if sort_by:
            params['scoring'] = sort_by

        url = f"{self.BASE_URL}/search?{urlencode(params)}"
        return self._fetch_feed(url)
