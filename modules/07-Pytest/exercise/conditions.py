status_code = 201

if status_code == 200:
    print("GET Request successful.")   
elif status_code ==201:
    print("POST Request successful.")
elif status_code == 204:
    print("No Content.")
elif status_code == 400:
    print("Bad Request.")
elif status_code == 401:
    print("Unauthorized.")
elif status_code == 403:
    print("Forbidden.")
elif status_code == 404:
    print("Not Found.")
elif status_code == 500:
    print("Internal Server Error.")

else:
    print("Unknown status code.") 