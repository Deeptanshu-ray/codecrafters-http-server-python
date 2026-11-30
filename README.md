# HTTP/1.1 Server in Python

A lightweight, concurrent HTTP/1.1 server built from scratch in Python using raw TCP sockets and multithreading.

## Features
- Concurrent client connections via `threading`
- Persistent HTTP/1.1 connections (`Connection: close` support)
- Path routing (`/`, `/echo/{str}`, `/user-agent`, `/files/{filename}`)
- Gzip response compression (`Accept-Encoding: gzip`)
- File serving and uploading (`GET` and `POST` on `/files/{filename}`)

## Prerequisites
- Python 3.8+ (uses only the Python standard library; no external dependencies required)
- Not compatible with windows
## Running the Server

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Deeptanshu-ray/codecrafters-http-server-python.git](https://github.com/Deeptanshu-ray/codecrafters-http-server-python.git)
   cd codecrafters-http-server-python
2. **Start the server:**
   ```bash
   python3 main.py
   ```
   *(Optional) To enable file serving/uploads on `/files/{filename}`, pass a target directory with `--directory`:*
   ```bash
   python3 main.py --directory /tmp/
   ```

The server will start listening on `http://localhost:4221`.

## Example Usage

Test endpoints using `curl` in a separate terminal:

```bash
# Base route
curl -v http://localhost:4221/

# Echo endpoint
curl -v http://localhost:4221/echo/hello

# Echo with gzip compression
curl -v -H "Accept-Encoding: gzip" --compressed http://localhost:4221/echo/hello

# User-Agent inspection
curl -v -H "User-Agent: custom-client/1.0" http://localhost:4221/user-agent

# Upload and retrieve a file (requires --directory flag)
curl -v -X POST -d "hello file" http://localhost:4221/files/test.txt
curl -v http://localhost:4221/files/test.txt
```
