businesses = [
    {"name": "TechNova Solutions", "location": "Koramangala, Bengaluru", "latitude": 12.9352, "longitude": 77.6245, "phone": "+91-9876543210", "state": "Karnataka", "country": "India", "email": "contact@technova.in"},
    {"name": "GreenLeaf Organics", "location": "Viman Nagar, Pune", "latitude": 18.5679, "longitude": 73.9143, "phone": "+91-9123456780", "state": "Maharashtra", "country": "India", "email": "info@greenleaforganics.in"},
    {"name": "OceanView Resorts", "location": "Calangute Beach, Goa", "latitude": 15.5525, "longitude": 73.7531, "phone": "+91-9988776655", "state": "Goa", "country": "India", "email": "reservations@oceanviewresorts.in"},
    {"name": "UrbanEats Cafe", "location": "Banjara Hills, Hyderabad", "latitude": 17.4120, "longitude": 78.4340, "phone": "+91-9876501234", "state": "Telangana", "country": "India", "email": "hello@urbaneats.in"},
    {"name": "MountainEdge Adventures", "location": "Manali, Himachal Pradesh", "latitude": 32.2432, "longitude": 77.1892, "phone": "+91-9090909090", "state": "Himachal Pradesh", "country": "India", "email": "team@mountainedge.in"}
]

with open("businesses.txt", "w") as f:
    for biz in businesses:
        for key, value in biz.items():
            f.write(f"{key.capitalize():12}: {value}\n")
        f.write("-" * 60 + "\n")

print("✅ businesses.txt file created successfully!")
