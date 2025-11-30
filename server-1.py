# Programming Assignment 1B: Web Server

# import socket module
from socket import *

serverSocket = socket(AF_INET, SOCK_STREAM)
# Prepare a server socket

#### Fill in start ####
serverPort = 50011
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print(f'Server is listening on port {serverPort}...')
#### Fill in end ####

while True:
    # Establish the connection
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()
    print(f'Connection from {addr}')

    try:
        # Receive the HTTP request message from the client
        message = connectionSocket.recv(1024).decode()
        print(f'Request received:\n{message}')

        # Extract the filename from the request
        # Example: "GET /HelloWorld.html HTTP/1.1" -> filename is "/HelloWorld.html"
        filename = message.split()[1]

        # Open the requested file (remove the leading '/')
        # filename[1:] removes the '/' so "/HelloWorld.html" becomes "HelloWorld.html"
        f = open(filename[1:])
        outputdata = f.read()
        f.close()

        # Send one HTTP header line into socket
        #### Fill in start ####
        # Send HTTP response header (status line)
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
        # Send additional headers
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode())  # Blank line separates headers from body
        #### Fill in end ####

        # Send the content of the requested file to the client
        connectionSocket.send(outputdata.encode())

        print('File sent successfully')
        connectionSocket.close()

    except IOError:
        # Send response message for file not found
        #### Fill in start ####
        print('404 - File Not Found')
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode())
        connectionSocket.send("<html><body><h1>404 Not Found</h1></body></html>\r\n".encode())
        #### Fill in end ####

        # Close client socket
        #### Fill in start ####
        connectionSocket.close()
        #### Fill in end ####

serverSocket.close()
