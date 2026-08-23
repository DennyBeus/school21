import sys

# список клиентов кто не видел письмо
def call_clients(clients, recipients):

    result = list(clients - recipients)

    print(result)

# список участников кто не мой клиент
def call_participants(clients, participants):

    result = list(participants - clients)

    print(result)

# список клиентов кто не участвовал в мероприятнии
def call_recipients(clients, participants):
    
    result = list(clients - participants)

    print(result)

def main():

    # мои клиенты
    clients = set(['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com'])
    # участники мероприятия
    participants = set(['walter@heisenberg.com', 'vasily@mail.ru',
    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com'])
    # клиенты кто посмотрел моё письмо
    recipients = set(['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is'])

    if len(sys.argv) == 2:
        mode = sys.argv[1]
        if mode == 'call_center':
            call_clients(clients, recipients)
        elif mode == 'potential_clients':
            call_participants(clients, participants)
        elif mode == 'loyalty_program':
            call_recipients(clients, participants)
        else:
            print('this func does not exist. try: \ncall_center\npotential_clients\nloyalty_program')
    else:
        return

if __name__ == '__main__':
    main()