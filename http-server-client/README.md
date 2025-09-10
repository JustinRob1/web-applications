# HTTP Server & Client

This project demonstrates a basic implementation of an HTTP server and client using Python sockets. It is designed to help understand the fundamentals of HTTP communication by building both sides of the protocol from scratch, without relying on high-level HTTP libraries.

## Purpose

The purpose of this project is to provide hands-on experience with:
- Low-level socket programming in Python
- The structure and flow of HTTP requests and responses
- Manual parsing and construction of HTTP messages
- Understanding percent-encoding and URL parsing

## Summary

- [`server.py`](server.py): Implements a simple HTTP server that can accept connections, parse HTTP requests, and send appropriate responses.
- [`httpclient.py`](httpclient.py): Implements an HTTP client that can connect to servers, send HTTP requests, and display responses.
- [`free-tests.py`](free-tests.py): Contains test cases to verify the functionality of the server and client.

## Assumptions

- No authentication, encryption, or advanced HTTP features are implemented.
- The server and client are designed to work with basic HTTP/1.0 or HTTP/1.1 requests.
- The server only handles simple GET and POST requests.

## How to Run

1. **Install Python**  
   Make sure you have Python 3 installed.

2. **Run the server**  
   In one terminal, start the server:
   ```sh
   python server.py
   ```

3. **Run the client**  
   In another terminal, you can run the client to make requests:
   ```sh
   python httpclient.py [URL]
   ```
   Replace `[URL]` with the address you want to request (e.g., `http://localhost:8080/`).

4. **Run tests (optional)**  
   To run the provided tests:
   ```sh
   python free-tests.py
   ```

## Citations

* [https://stackoverflow.com/questions/47658584/implementing-http-client-with-sockets-without-http-libraries-with-python](https://stackoverflow.com/questions/47658584/implementing-http-client-with-sockets-without-http-libraries-with-python)
* [https://docs.python.org/3/howto/sockets.html](https://docs.python.org/3/howto/sockets.html)
* [https://en.wikipedia.org/wiki/Percent-encoding](https