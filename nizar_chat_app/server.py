import threading
import socket

host = '127.0.0.1'
port = 3000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((host, port))

server.listen(5)

clientsData = dict()


def distribute_for_all_Clients(message, Clientip):

    for id, client in clientsData.items():
        if(client == Clientip):
            continue

        client.send(message)


def private(message, target, client):

    try:
        id = target.split(" with ")[1]

        clientsData[id].send(
            f'private chat {find_client(client)}: {message}'.encode('utf-8')
        )

        while True:

            message = client.recv(1024).decode('utf-8')

            if 'exit' in message:
                clientsData[id].send(
                    f'{find_client(client)} has exit private chat'.encode('utf-8')
                )
                break

            clientsData[id].send(
                f'{find_client(client)}: {message}'.encode('utf-8')
            )

    except:
        client.send(
            'There is no one with the target ID'.encode()
        )


def handle_client(client):

    while True:

        try:

            message = client.recv(1024)

            if not message:
                break

            packet = parse_text(message)

            if message.decode('utf-8') == 'id?':

                for id in clientsData.keys():

                    if client == clientsData[id]:
                        continue

                    client.send(id.encode('utf-8'))

            elif 'private' in packet[1]:

                private(packet[0], packet[1], client)

            else:

                distribute_for_all_Clients(
                    f'{find_client(client)}: {packet[0]}'.encode('utf-8'),
                    client
                )

        except:
            break

    client.close()

    for id, c in list(clientsData.items()):

        if c == client:

            del clientsData[id]

            distribute_for_all_Clients(
                f'{id} disconnected from chat'.encode('utf-8'),
                client
            )

            break


def parse_text(message):

    text = message.decode(('ascii'))
    textList = text.split(">>")
    text = textList[0]
    target = "all"

    if len(textList) > 1:

        target = textList[0]

        text = textList[1]

    return (text, target)


def find_client(searchClient):

    for id, client in clientsData.items():

        if client == searchClient:
            return id


def receive():

    while True:

        print('Server is now running...')

        client, Address = server.accept()

        print('Connected with', str(Address))

        client.send('ID?'.encode('UTF-8'))

        ID = client.recv(1024).decode('UTF-8')

        clientsData[ID] = client

        print('Client ID:', ID.encode('UTF-8'))

        distribute_for_all_Clients(
            f'{ID} joined the chat'.encode('utf-8'),
            client
        )

        client.send(
            f'''Welcome to the chat room
To start a private chat use:
(private chat with id>>message)

Type exit to end private chat'''
            .encode('utf-8')
        )

        thread = threading.Thread(
            target=handle_client,
            args=(client,)
        )

        thread.start()


# Run server
if __name__ == "__main__":
    receive()