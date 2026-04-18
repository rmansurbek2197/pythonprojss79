from http.client import HTTPResponse
from urllib.parse import urlparse
from socket import create_connection


class HttpRequestParser:
    def __init__(self, url):
        self.url = url
        self.parsed_url = urlparse(url)
        self.host = self.parsed_url.hostname
        self.port = self.parsed_url.port
        self.path = self.parsed_url.path
        self.query = self.parsed_url.query

    def send_request(self):
        sock = create_connection((self.host, self.port or 80))
        request = f"GET {self.path}?{self.query} HTTP/1.1\r\nHost: {self.host}\r\nConnection: close\r\n\r\n"
        sock.sendall(request.encode())
        response = HTTPResponse(sock)
        return response


class HttpResponseParser:
    def __init__(self, response):
        self.response = response

    def parse_response(self):
        return {
            'status': self.response.status,
            'reason': self.response.reason,
            'headers': dict(self.response.getheaders()),
            'body': self.response.read()
        }


def main():
    url = 'http://example.com/path?a=1&b=2'
    parser = HttpRequestParser(url)
    response = parser.send_request()
    response_parser = HttpResponseParser(response)
    parsed_response = response_parser.parse_response()
    print(parsed_response)


if __name__ == "__main__":
    main()