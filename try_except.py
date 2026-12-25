# import requests

# try:
#     response = requests.get("https://jsonplaceholder.typicode.com/users/19999", timeout=10)
#     response.raise_for_status()
#     print("Success")
    
# except requests.exceptions.RequestException as error:
#     # print(requests.exceptions.RequestException)
#     print("Something went wrong:", error)

answer = input("Enter a number:")
print(type(answer))
number = int(answer)
print(number * 2)