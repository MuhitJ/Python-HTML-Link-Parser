url = "http://books.toscrape.com/"
from urllib.request import urlopen

from urllib.parse import urljoin


from html.parser import HTMLParser

class LinkParser(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self)

        self.url = url
        
        self.linkCollection = []
    def handle_starttag(self, tag, attrs):
        for attr in attrs:
            
            if tag == "a":
                if attr[0] == "href":
                    absolute_path = urljoin(self.url, attr[1])
                    print(absolute_path)
                    print(attr[1])
                    self.linkCollection.append(attr[1])
    def getLinks(self):
        return self.linkCollection

                
response = urlopen(url)
html = response.read().decode().lower()            
linkparser = LinkParser()
linkparser.feed(html)
