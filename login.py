import boto3

# Connect to DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
table = dynamodb.Table('Users')

def add_user(username, password):
    table.put_item(
        Item={
            'username': username,
            'password': password
        }
    )
    print("User added successfully!")

def login(username, password):
    response = table.get_item(
        Key={'username': username}
    )

    if 'Item' in response:
        if response['Item']['password'] == password:
            print("Login successful!")
        else:
            print("Incorrect password!")
    else:
        print("User does not exist!")

# Simple CLI Menu
while True:
    print("\n1. Add User")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        u = input("Enter username: ")
        p = input("Enter password: ")
        add_user(u, p)

    elif choice == "2":
        u = input("Enter username: ")
        p = input("Enter password: ")
        login(u, p)

    elif choice == "3":
        break
p