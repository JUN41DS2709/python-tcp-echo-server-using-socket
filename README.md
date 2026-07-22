# TCP Echo Server

A simple TCP Echo Server built with Python's `socket` module as a practice project to understand the basics of socket programming and client-server communication.

## Features

- TCP-based client-server communication
- Echoes back the exact message sent by the client
- Continuous communication until the client exits
- Uses Python's built-in `socket` module

## Project Structure

```text
.
├── echo_server.py
├── echo_client.py
└── README.md
```

> **Note:** If your files are currently named `client.py` and `server.py`, consider renaming them to `echo_server.py` and `echo_client.py` for clarity.

## How It Works

1. The server starts and listens for incoming connections.
2. The client connects to the server.
3. The client sends a message.
4. The server receives the message.
5. The server sends the same message back.
6. The client displays the echoed response.

## Example

### Server

```text
Waiting for connection...
Client connected.

Received: hello
Received: python
Received: socket
```

### Client

```text
Connected to the server.

Enter Message: hello
Echo: hello

Enter Message: python
Echo: python

Enter Message: socket
Echo: socket
```

## Requirements

- Python 3.x

No external libraries are required.

## Learning Objectives

This project was built to practice:

- Creating TCP sockets
- Binding and listening on a port
- Accepting client connections
- Sending and receiving data
- Encoding and decoding messages
- Basic client-server communication

## Future Improvements

- Handle multiple clients
- Add threading
- Improve error handling
- Graceful connection shutdown
- Add logging

## License

This project is available under the MIT License.
