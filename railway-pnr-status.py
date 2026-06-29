import requests

print("--- Simple PNR Status Checker ---")

pnr = input("Enter your 10-digit PNR number: ")
api_url = "https://irctc1.p.rapidapi.com/api/v3/getPNRStatus"
api_key = "PUT_YOUR_API_KEY_HERE"

headers = {
    "X-RapidAPI-Key": api_key,
    "X-RapidAPI-Host": "irctc1.p.rapidapi.com"
}

print("\nChecking status... please wait.")

try:
    response = requests.get(api_url, headers=headers, params={"pnrNumber": pnr})
    data = response.json()
    ticket_info = data["data"]
    train_name = ticket_info["trainInfo"]["name"]
    boarding = ticket_info["boardingStation"]
    destination = ticket_info["destinationStation"]
    
    print("\n=== YOUR TICKET DETAILS ===")
    print(f"Train Name: {train_name}")
    print(f"From: {boarding} to {destination}")
    print("===========================\n")

    passengers = ticket_info["passengerInfo"]
    
    for index, person in enumerate(passengers):
        seat = f"{person['currentCoach']}-{person['currentBerthNo']}"
        print(f"Passenger {index + 1} Status: {seat}")

except Exception:
    print("\nOops! Something went wrong.")
    print("Make sure your PNR is correct and you pasted your API key.")