from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8000


class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        # 1. Отправляем успешный статус ответа 200 OK
        self.send_response(200)

        # 2. Меняем тип данных на HTML (как просит задание)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        # 3. Читаем файл из папки templates через менеджер контекста
        with open(r"C:\Users\Admin\PycharmProjects\bootstrap_web\templates\contacts.html", "r", encoding="utf-8") as file:
            html_content = file.read()

        # 4. Отправляем страницу пользователю
        self.wfile.write(bytes(html_content, "utf-8"))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Сервер запущен: http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        webServer.server_close()
        print("\nСервер остановлен.")

