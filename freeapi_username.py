import requests

def fetch_random_meals_freeapi():
    url = "https://api.freeapi.app/api/v1/public/meals?page=1&limit=10&query=rice"

    response = requests.get(url)
    # print(response)

    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]["data"]
        return user_data
    else:
        raise Exception("Failed to fetch user data")
    
def main():
    try:
        contents = fetch_random_meals_freeapi()
        for content in contents:
            print(content["strMeal"])
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()