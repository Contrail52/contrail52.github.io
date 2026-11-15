# Simple script to start a local http server
# and automatically open the home page in the 
# user's default browser.
# -- Contrail52

import http.server
import socketserver
import webbrowser
import threading
import sys

url = 'http://localhost:8080/index.html'

def run():
    handler = http.server.SimpleHTTPRequestHandler
    global httpd
    with socketserver.TCPServer(("", 8080), handler) as httpd:
        httpd.serve_forever()

def maintain():
    webbrowser.open_new(url)
    while True:
        user_input = input()
        if user_input.lower() == 'exit':
            print('Shutting down!')
            threading.Timer(0.1, httpd.shutdown).start()
            break

if __name__ == '__main__':
    threading.Timer(1.0, maintain).start()
    run()