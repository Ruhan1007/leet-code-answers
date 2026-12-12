class Codec:

    def __init__(self):
        self.urls = {}

    def encode(self, longUrl: str) -> str:
        shortUrl = str(len(self.urls))
        self.urls[shortUrl] = longUrl
        return "http://tinyurl.com/" + shortUrl

    def decode(self, shortUrl: str) -> str:
        key = shortUrl.split("/")[-1]
        return self.urls[key]