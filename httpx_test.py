import httpx

response = httpx.get("https://petstore.swagger.io/v2/user/login/?username=unknown_user11&password=312")

print(response.json())
print(response.status_code)