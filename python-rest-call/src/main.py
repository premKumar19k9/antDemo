import json
import Restcall

if __name__ == "__main__":
    Restcall_instance = Restcall.Restcall()
    url = "https://jsonplaceholder.typicode.com/posts"
    headers = {"Content-Type": "application/json"}
    Resp = Restcall_instance.get(url, headers)
    print("Status Code:", Resp.status_code)
    print("Response Body:", Resp.json())
    print("Response Headers:", Resp.headers)
    print("Response Data:", Resp.text)


if __name__ == "__main__":
    Restcall_instance = Restcall.Restcall()
    api_url = "https://jsonplaceholder.typicode.com/todos"
    todo = {"userId": 1, "title": "Buy milk", "completed": False}
    response = Restcall_instance.post(url = api_url, json = todo)
    print("Status Code:", response.status_code)
    print("Response Body:", response.json())
    print("Response Headers:", response.headers)
    print("Response Data:", response.text)

if __name__ == "__main__":
    Restcall_instance = Restcall.Restcall()
    api_url = "https://jsonplaceholder.typicode.com/todos"
    todo = {"userId": 1, "title": "Buy food", "completed": False}
    headers = {"Content-Type": "application/json"}
    response = Restcall_instance.post(api_url, data=json.dumps(todo), headers=headers)
    print("Status Code:", response.status_code)
    print("Response Body:", response.json())
    print("Response Headers:", response.headers)
    print("Response Data:", response.text)

if __name__ == "__main__":
    Restcall_instance = Restcall.Restcall()
    api_url = "https://jsonplaceholder.typicode.com/todos/10"
    response = Restcall_instance.get(api_url)
    print(response.json())
    todo = {"userId": 1, "title": "Wash Bike", "completed": True}
    response = Restcall_instance.put(api_url, json=todo)
    print(response.json())

if __name__ == "__main__":
    Restcall_instance = Restcall.Restcall()
    api_url = "https://jsonplaceholder.typicode.com/todos/101"
    response = Restcall_instance.delete(api_url)
    print("Status Code:", response.status_code)
    print("Response Body:", response.json())