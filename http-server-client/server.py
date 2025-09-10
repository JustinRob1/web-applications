#!/usr/bin/env python3

"""
A basic Python 3 HTTP/1.1 server.
"""

import socketserver
import pathlib

HOST = "0.0.0.0"
PORT = 8000
BUFSIZE = 4096
LINE_ENDING = '\r\n'
SERVE_PATH = pathlib.Path('www').resolve()
HTTP_1_1 = 'HTTP/1.1'

class LabHttpTcpServer(socketserver.TCPServer):
    allow_reuse_address = True
    
# Handler class processes incoming HTTP requests
class LabHttpTcpHandler(socketserver.StreamRequestHandler):
    def __init__(self, *args, **kwargs):
        self.charset = "UTF-8"
        # Sets serve path to the absolute path of the www directory
        self.serve_path = pathlib.Path("www").resolve()
        super().__init__(*args, **kwargs)
        
    # Sends line of text to the writable file object self.wfile
    # Write method is called on the wfile object to send the utf-8 encoded bytes
    def send_line(self, line):
        self.wfile.write((line + LINE_ENDING).encode(self.charset, 'ignore'))

    def handle(self):
        # From the lab instructions
        # Calls recv() multiple times until a newline character is reached
        # Decodes the line using utf-8 and prints it
        # This is the response like GET /index.html HTTP/1.1
        request_line = self.rfile.readline().strip().decode('utf-8')
        print("<", request_line)
        
        # Splits the request line into method (GET) and path (/index.html)
        method, path, _ = request_line.split(' ', 2)
        
        # percent decodes the encoded path
        path = self.percent_decode(path)
          
        # Our server only GET methods, all other methods are met with a 405 error
        if method == "GET":
            self.handle_get(path)
        else:
            self.send_error(405, "Method Not Allowed")
    
    # Handles GET requests
    def handle_get(self, path):
        # Serve index.html when directories (paths ending in /) are accessed
        if path.endswith("/"):
            path = path + "index.html"
        
        # The following function from Microsoft, Copilot, "How can I make the path to the file absolute?", 2024-09-16
        # The following blocks of code made with the help of the following source:
        # https://docs.python.org/3/library/pathlib.html
        # Removes the leading /, joins the base directory with the stripped path
        # resolve() then returns the absolute path of the file
        file_path = (self.serve_path / path.lstrip("/")).resolve()
        
        # The following function from Microsoft, Copilot, "How can I make sure that my server only serves 
        # paths from the './www' directory? For example, '../../../../../../../../../../etc/os-release' is not allowed", 2024-09-16
        try:
            file_path.relative_to(self.serve_path)
        except ValueError:
            self.send_error(403, "Forbidden")
            return
        
        # The following blocks of code made with the help of the following source:
        # https://www.codementor.io/@joaojonesventura/building-a-basic-http-server-from-scratch-in-python-1cedkg0842
        # Comments are my own
        
        # Check if we are in a directory and the directory path does not end with a /
        # Use a 301 Moved Permanently redirect for directory paths not ending in /
        if file_path.is_dir() and not file_path.name.endswith("/"):
            # Send our response code, location header and empty line
            self.send_response(301, "Moved Permanently")
            self.send_header("Location", path + '/')
            self.end_headers()
            return
        
        # Check if the file path exists and is a file
        # If not then send a 404 Not Found error
        if file_path.exists() and file_path.is_file():
            content_type = ""
            # Our server only serves html and css files
            ext = file_path.suffix.lower()
            if ext == ".html":
                content_type = "text/html"
            if ext == ".css":
                content_type = "text/css"
            
            # If our file is an html or css file, we send the file to the client
            # else we send a 404 error
            if content_type:
                # Send response header, content type, content length and empty line
                self.send_response(200, "OK")
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", len(file_path.read_bytes()))
                self.end_headers()
                # Sends the file content to the client
                # The following block of code from Microsoft, Copilot, "How can I write the file 
                # content to the client?", 2024-09-16
                with file_path.open('rb') as file:
                    self.wfile.write(file.read())
            else:
                self.send_error(404, "Not Found")
        else:
            self.send_error(404, "Not Found")

    # Sends the response
    def send_response(self, code, message):
        self.send_line(f"{HTTP_1_1} {code} {message}")

    # Sends the header, For example "Content-Type: text/html"
    def send_header(self, key, value):
        self.send_line(f"{key}: {value}")

    # Sends an empty line to indicate the end of the headers
    def end_headers(self):
        self.send_line("")

    # Sends an error response
    def send_error(self, code, message):
        self.send_response(code, message)
        self.end_headers()
    
    # The following function from Microsoft, Copilot, "Decode the percent encoded path", 2024-09-16
    # Comments are my own
    def percent_decode(self, path):
        result = []
        i = 0
        while i < len(path):
            # Check if the current character is a percent sign and there are at least two characters left
            if path[i] == '%' and i + 2 < len(path):
                # Extracts the hexadecimal value following the percent sign and converts it 
                # to its corresponding ASCII character using char(), the '%' is skipped
                hex_value = path[i+1:i+3]
                result.append(chr(int(hex_value, 16)))
                # Skips the percent sign and the two hexadecimal characters
                i += 3
            # If the character is unreseved then we just append it to the result list
            else:
                result.append(path[i])
                i += 1
        # Joins all the charcters in the result list into a single string
        return ''.join(result)
        
def main():
    # From https://docs.python.org/3/library/socketserver.html, The Python Software Foundation, downloaded 2024-01-07
    # Creates a context manager for LabHttpTcpServer that is initialized with the HOST, PORT and LabHttpTcpHandler
    # The LabHttpTcpServer listens on the HOST and PORT and handles requests with the LabHttpTcpHandler class.
    with LabHttpTcpServer((HOST, PORT), LabHttpTcpHandler) as server:
        print("server is starting")
        print("running")
        # Method from socketserver.TCPServer that indefinitely handles requests
        server.serve_forever()

if __name__ == "__main__":
    main()
