from sys import argv
import socket

def help():
    print("httpclient.py [GET/POST] [URL] [key1] [value1] [key2] [value2] ...\n")

class HTTPResponse:
    def __init__(self, code=200, body=""):
        self.code = code
        self.body = body

class HTTPClient:
    def connect(self, host, port):
        # Check if the host is an IPv6 address
        # socket.AF_INET : represents the address type (for IPv4, IPv6, and DNS names)
        # socket.SOCK_STREAM : represents the socket type (TCP socket)
        if ":" in host:
            self.socket = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
        else:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((host, port))

    # First line of the request looks like: HTTP/1.1 200 OK
    # Split the data by spaces and get the second element (which is the status code)
    def get_code(self, data):
        return int(data.split()[1])

    # Header is everything before the first occurence of double CRLF sequence
    def get_headers(self, data):
        return data.split("\r\n\r\n")[0]

    # Body is everything after the first occurence of double CRLF sequence
    def get_body(self, data):
        return data.split("\r\n\r\n")[1]
    
    # Our request string is converted to bytes using the encode method and 
    # then sent to the server using the sendall method
    def sendall(self, data):
        self.socket.sendall(data.encode('utf-8'))
        
    def close(self):
        self.socket.close()

    # Receive the response
    def read_response(self):
        # Response is a byte string
        # Converts the socket into a file-like object (sock_file) using the makefile('rb') method,
        # which allows the response to read raw bytes. The function reads all the data from the server 
        # in one go and stores it in a byte string called response. Finally, it returns this byte string, 
        # containing the full response, including headers and any accompanying data, such as HTML content 
        # or binary files. 
        response = b""
        with self.socket.makefile('rb') as sock_file:  
            response = sock_file.read()
        
        # Split header from and body at the first occurnece of double CRLF sequence
        # Check if the header contains 'iso-8859-1', if so, decode the response using iso-8859-1
        # Otherwise, decode the response using utf-8
        headers, _  = response.split(b"\r\n\r\n", 1)
        if b'iso-8859-1' in headers.lower():
            return response.decode("iso-8859-1")
        else:
            return response.decode("utf-8")
    
    # The following function was made with the help of the following source (urlparse function): 
    # https://github.com/python/cpython/blob/3.12/Lib/urllib/parse.py
    def parse_url(self, url):
        if not url.startswith("http://"):
            raise ValueError("URL must start with http://")
        
        url = url[7:]
        
        # Split the host/port from the path
        # If no path is given, use "/" as default
        if "/" in url:
            host_port, path = url.split("/", 1)
            path = "/" + path
        else:    
            host_port = url
            path = "/"

        path = self.percent_encode(path, True)

        # The following if statement from Microsoft, Copilot, "If the address is 
        # ipv6 then remove the square brackets. Handle the case where no port is specified.", 2024-09-16
        # Comments are my own
        if host_port.startswith("["):
            end_idx = host_port.rfind("]")
            host = host_port[1:end_idx]  
            # Check that the next character is a colon, if so, extract the port number
            # We check end_idx + 1 < len(host_port) to avoid an index out of bounds error
            if end_idx + 1 < len(host_port) and host_port[end_idx + 1] == ':':
                # Return everything after the colon as the port number
                port = int(host_port[end_idx + 2:])
            else:
                port = 80
        else:
            if ":" in host_port:
                host, port = host_port.split(":")
                port = int(port)
            else:
                host = host_port
                port = 80

        return host, port, path
    
    # The following function was made with the help of the following source (quote function): 
    # https://github.com/python/cpython/blob/3.12/Lib/urllib/parse.py
    def percent_encode(self, unencoded, is_path=True):
        # Unencoded becomes a byte string
        unencoded = unencoded.encode()
        
        # If the string is a path, we need to percent encode "/"
        if is_path:
            safe = b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.~/'
        else:
            safe = b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.~'
        # Iterate through each byte in the unencoded byte string, change the byte to the two-digit hexadecimal
        # percent encoding if the character is reserved, otherwise keep the character as is
        encoded = ''.join(['%{:02X}'.format(c) if c not in safe else chr(c) for c in unencoded])
        return encoded
    
    def get(self, url, args=None):
        host, port, path = self.parse_url(url)
        self.connect(host, port)
        query = ""
        # Check if there are any arguments, if so percent encode them. Each key-value pair is separated by a "&"
        # Add "?" since query parameters are separated by a "?"
        # The following if statement from Microsoft, Copilot, "Add the parameters from the args dictionary
        # into th equery parameters.", 2024-09-16
        if args:
            query = "&".join([f"{self.percent_encode(k, False)}={self.percent_encode(v, False)}" for k, v in args.items()])
            query = "?" + query
            
        # The follow request string was made with the help of the folowing source:
        # https://www.internalpointers.com/post/making-http-requests-sockets-python
        # https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages
        request = f"GET {path}{query} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
        self.sendall(request)
        response = self.read_response()
        self.close()
        code = self.get_code(response)
        body = self.get_body(response)
        return HTTPResponse(code, body)

    def post(self, url, args=None):
        host, port, path = self.parse_url(url)
        self.connect(host, port)
        body = ""
        # Check if there are any arguments, if so percent encode them then separate each pair by a "&"
        # The following if statement from Microsoft, Copilot, "Add the parameters from the args dictionary
        # into th equery parameters.", 2024-09-16
        if args:
            body = "&".join([f"{self.percent_encode(k, False)}={self.percent_encode(v, False)}" for k, v in args.items()])
            
        # The follow request string was made with the help of the following sources:
        # https://www.internalpointers.com/post/making-http-requests-sockets-python
        # https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages
        request = f"POST {path} HTTP/1.1\r\nHost: {host}\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n{body}"
        self.sendall(request)
        response = self.read_response()
        self.close()
        code = self.get_code(response)
        body = self.get_body(response)
        return HTTPResponse(code, body)
    
    def command(self, command, url, args):
        assert isinstance(url, str)
        assert isinstance(args, dict)
        if command == "POST":
            return self.post(url, args)
        elif command == "GET":
            return self.get(url, args)
        else:
            raise ValueError("not get or post")
    
if __name__ == "__main__":
    client = HTTPClient()
    if len(argv) < 3:
        help()
    else:
        method = argv[1]
        url = argv[2]
    key = None
    args = dict()
    for arg in argv[3:]:
        if key is None:
            key = arg
        else:
            args[key] = arg
            key = None
    if key is not None:
        args[key] = ""
    result = client.command(method, url, args)