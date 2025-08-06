from news_client.client import GoogleNewsRSS
from datetime import datetime
import textwrap
import re

# Color support with fallback
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    COLOR_ENABLED = True
except ImportError:
    COLOR_ENABLED = False
    Fore = Style = None


def highlight(text: str, color=None) -> str:
    if COLOR_ENABLED and color:
        return f"{color}{text}{Style.RESET_ALL}"
    return text


def clean_html(raw_html: str) -> str:
    """Strip HTML tags from summary/description."""
    cleanr = re.compile('<.*?>')
    return re.sub(cleanr, '', raw_html).replace("&nbsp;", " ").strip()


def print_wrapped_block(label: str, content: str, width=74, color=None):
    """Print a multiline block with wrapping and optional content color."""
    label_colored = highlight(label, Fore.BLUE)
    print(f"│ {label_colored:<12}:".ljust(88) + "│")
    for line in textwrap.wrap(content, width=74):
        text = highlight(line, color) if color else line
        print(f"│    {text.ljust(width)} │")


if __name__ == "__main__":
    client = GoogleNewsRSS()

    articles = client.search_news(
        query="CANARA BANK Stock news",
        intitle=True,
        sort_by="date"
    )

    sorted_articles = sorted(articles, key=lambda x: x.published_date, reverse=True)

    for idx, article in enumerate(sorted_articles, start=1):
        print("┌" + "─" * 79 + "┐")
        print(f"│ {highlight('📰 ARTICLE #' + str(idx), Fore.YELLOW).ljust(85)} │")
        print("├" + "─" * 79 + "┤")

        print(f"│ {highlight('🕒 Published', Fore.BLUE)} : {article.published_date.strftime('%Y-%m-%d %H:%M:%S').ljust(62)} │")
        print(f"│ {highlight('📌 Source', Fore.BLUE)}    : {article.source.name.ljust(62)} │")
        print(f"│ {highlight('🌐 Source URL', Fore.BLUE)}: {article.source.url.ljust(62)} │")

        print_wrapped_block("📖 Title", article.title, color=Fore.CYAN, width=83)
        print_wrapped_block("🔗 Link", article.link)
        print("├" + "─" * 79 + "┤")

        summary = clean_html(article.description)
        print_wrapped_block("📝 Summary", summary)
        print("└" + "─" * 79 + "┘\n")
