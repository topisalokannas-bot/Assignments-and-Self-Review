Author: Topi Salokannas
import re
import urllib.error
import urllib.request
from html.parser import HTMLParser


DANGEROUS_WORDS = {
    "bomb",
    "kill",
    "murder",
    "terror",
    "terrorist",
    "terrorists",
    "terrorism"
}


class TextExtractor(HTMLParser):
    """Kerää HTML-sivun tekstisisällön."""

    def __init__(self):
        super().__init__()
        self.text = []

    def handle_data(self, data):
        self.text.append(data)

    def get_text(self):
        return " ".join(self.text)


def count_dangerous_words(text):
    """Laskee vaaralliset sanat tekstistä."""
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    count = 0

    for word in words:
        if word in DANGEROUS_WORDS:
            count += 1

    return count


def save_file(path, content):
    """Tallentaa tiedoston."""
    try:
        with open(path, "wb") as file:
            file.write(content)

        print(f"Saving succeeded to: {path}")

    except OSError:
        print("Saving failed.")


def main():
    """Pääohjelma."""
    url = input("Give me a valid URL to download? ").strip()

    if url == "":
        print("URL cannot be empty.")
        return

    try:
        with urllib.request.urlopen(url) as response:
            content = response.read()

            content_type = response.headers.get_content_type()
            charset = response.headers.get_content_charset()

            is_html = content_type == "text/html"
            is_utf8 = charset is not None and charset.lower() == "utf-8"

            if is_html and is_utf8:
                try:
                    html_text = content.decode("utf-8")

                    parser = TextExtractor()
                    parser.feed(html_text)

                    visible_text = parser.get_text()

                    dangerous_count = count_dangerous_words(
                        visible_text
                    )

                    print(
                        f"Number of dangerous words: "
                        f"{dangerous_count}"
                    )

                except UnicodeDecodeError:
                    print(
                        "Doesn't appear to be an HTML file "
                        "with utf-8 encoding."
                    )

            else:
                print(
                    "Doesn't appear to be an HTML file "
                    "with utf-8 encoding."
                )

            save_path = input(
                "Give me a valid path to save the contents? "
            ).strip()

            if save_path == "":
                print("Saving failed.")
                return

            save_file(save_path, content)

    except urllib.error.URLError:
        print(f"Error opening url: {url}")

    except ValueError:
        print("Malformed URL.")


if __name__ == "__main__":
    main()