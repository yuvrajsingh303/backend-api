
from fastapi import FastAPI

app = FastAPI(
    title="Yuvraj Singh Jhala API",
    description="A FastAPI project for player verification and ranking system",
    version="1.0.0"
)

# User records
info = {
    1: {"name": "Rahul", "risk": "Low", "city": "Udaipur"},
    2: {"name": "Amit", "risk": "Medium", "city": "Jaipur"},
    3: {"name": "Priya", "risk": "High", "city": "Delhi"},
    4: {"name": "Neha", "risk": "Low", "city": "Mumbai"},
    5: {"name": "Rohit", "risk": "Medium", "city": "Pune"},
    6: {"name": "Anjali", "risk": "High", "city": "Kota"},
    7: {"name": "Vikas", "risk": "Low", "city": "Jodhpur"},
    8: {"name": "Sneha", "risk": "Medium", "city": "Ajmer"},
    9: {"name": "Karan", "risk": "High", "city": "Indore"},
    10: {"name": "Pooja", "risk": "Low", "city": "Bhopal"},
    11: {"name": "Arjun", "risk": "Medium", "city": "Surat"},
    12: {"name": "Simran", "risk": "High", "city": "Ahmedabad"},
    13: {"name": "Deepak", "risk": "Low", "city": "Kota"},
    14: {"name": "Kavita", "risk": "Medium", "city": "Udaipur"},
    15: {"name": "Mohit", "risk": "High", "city": "Jaipur"},
    16: {"name": "Riya", "risk": "Low", "city": "Delhi"},
    17: {"name": "Sahil", "risk": "Medium", "city": "Mumbai"},
    18: {"name": "Isha", "risk": "High", "city": "Pune"},
    19: {"name": "Varun", "risk": "Low", "city": "Jodhpur"},
    20: {"name": "Tanya", "risk": "Medium", "city": "Ajmer"},
    21: {"name": "Manish", "risk": "High", "city": "Indore"},
    22: {"name": "Nisha", "risk": "Low", "city": "Bhopal"},
    23: {"name": "Akash", "risk": "Medium", "city": "Surat"},
    24: {"name": "Meera", "risk": "High", "city": "Ahmedabad"},
    25: {"name": "Gaurav", "risk": "Low", "city": "Kota"},
    26: {"name": "Aarti", "risk": "Medium", "city": "Udaipur"},
    27: {"name": "Harsh", "risk": "High", "city": "Jaipur"},
    28: {"name": "Divya", "risk": "Low", "city": "Delhi"},
    29: {"name": "Nitin", "risk": "Medium", "city": "Mumbai"},
    30: {"name": "Komal", "risk": "High", "city": "Pune"},
    31: {"name": "Rakesh", "risk": "Low", "city": "Jodhpur"},
    32: {"name": "Muskan", "risk": "Medium", "city": "Ajmer"},
    33: {"name": "Abhishek", "risk": "High", "city": "Indore"},
    34: {"name": "Sakshi", "risk": "Low", "city": "Bhopal"},
    35: {"name": "Yash", "risk": "Medium", "city": "Surat"},
    36: {"name": "Payal", "risk": "High", "city": "Ahmedabad"},
    37: {"name": "Ankit", "risk": "Low", "city": "Kota"},
    38: {"name": "Shreya", "risk": "Medium", "city": "Udaipur"},
    39: {"name": "Varsha", "risk": "High", "city": "Jaipur"},
    40: {"name": "Tarun", "risk": "Low", "city": "Delhi"},
    41: {"name": "Ravi", "risk": "Medium", "city": "Mumbai"},
    42: {"name": "Kriti", "risk": "High", "city": "Pune"},
    43: {"name": "Suresh", "risk": "Low", "city": "Jodhpur"},
    44: {"name": "Maya", "risk": "Medium", "city": "Ajmer"},
    45: {"name": "Nikhil", "risk": "High", "city": "Indore"},
    46: {"name": "Preeti", "risk": "Low", "city": "Bhopal"},
    47: {"name": "Aman", "risk": "Medium", "city": "Surat"},
    48: {"name": "Ritu", "risk": "High", "city": "Ahmedabad"},
    49: {"name": "Kunal", "risk": "Low", "city": "Kota"},
    50: {"name": "Jaya", "risk": "Medium", "city": "Udaipur"},
    51: {"name": "Sandeep", "risk": "High", "city": "Jaipur"},
    52: {"name": "Alka", "risk": "Low", "city": "Delhi"},
    53: {"name": "Pankaj", "risk": "Medium", "city": "Mumbai"},
    54: {"name": "Naina", "risk": "High", "city": "Pune"},
    55: {"name": "Ajay", "risk": "Low", "city": "Jodhpur"},
    56: {"name": "Mansi", "risk": "Medium", "city": "Ajmer"},
    57: {"name": "Varsha", "risk": "High", "city": "Indore"},
    58: {"name": "Rohan", "risk": "Low", "city": "Bhopal"},
    59: {"name": "Tanvi", "risk": "Medium", "city": "Surat"},
    60: {"name": "Dev", "risk": "High", "city": "Ahmedabad"},
    61: {"name": "Shivam", "risk": "Low", "city": "Kota"},
    62: {"name": "Khushi", "risk": "Medium", "city": "Udaipur"},
    63: {"name": "Naveen", "risk": "High", "city": "Jaipur"},
    64: {"name": "Ishita", "risk": "Low", "city": "Delhi"},
    65: {"name": "Lokesh", "risk": "Medium", "city": "Mumbai"},
    66: {"name": "Sonia", "risk": "High", "city": "Pune"},
    67: {"name": "Chirag", "risk": "Low", "city": "Jodhpur"},
    68: {"name": "Pallavi", "risk": "Medium", "city": "Ajmer"},
    69: {"name": "Rajat", "risk": "High", "city": "Indore"},
    70: {"name": "Ayesha", "risk": "Low", "city": "Bhopal"},
    71: {"name": "Hemant", "risk": "Medium", "city": "Surat"},
    72: {"name": "Diya", "risk": "High", "city": "Ahmedabad"},
    73: {"name": "Pranav", "risk": "Low", "city": "Kota"},
    74: {"name": "Suman", "risk": "Medium", "city": "Udaipur"},
    75: {"name": "Varun", "risk": "High", "city": "Jaipur"},
    76: {"name": "Ananya", "risk": "Low", "city": "Delhi"},
    77: {"name": "Ramesh", "risk": "Medium", "city": "Mumbai"},
    78: {"name": "Tina", "risk": "High", "city": "Pune"},
    79: {"name": "Girish", "risk": "Low", "city": "Jodhpur"},
    80: {"name": "Rashmi", "risk": "Medium", "city": "Ajmer"},
    81: {"name": "Abhay", "risk": "High", "city": "Indore"},
    82: {"name": "Sonal", "risk": "Low", "city": "Bhopal"},
    83: {"name": "Mayank", "risk": "Medium", "city": "Surat"},
    84: {"name": "Kiran", "risk": "High", "city": "Ahmedabad"},
    85: {"name": "Rohini", "risk": "Low", "city": "Kota"},
    86: {"name": "Naman", "risk": "Medium", "city": "Udaipur"},
    87: {"name": "Geeta", "risk": "High", "city": "Jaipur"},
    88: {"name": "Saurabh", "risk": "Low", "city": "Delhi"},
    89: {"name": "Aarav", "risk": "Medium", "city": "Mumbai"},
    90: {"name": "Diya", "risk": "High", "city": "Pune"},
    91: {"name": "Mukul", "risk": "Low", "city": "Jodhpur"},
    92: {"name": "Priti", "risk": "Medium", "city": "Ajmer"},
    93: {"name": "Rohit", "risk": "High", "city": "Indore"},
    94: {"name": "Sanya", "risk": "Low", "city": "Bhopal"},
    95: {"name": "Vivek", "risk": "Medium", "city": "Surat"},
    96: {"name": "Nidhi", "risk": "High", "city": "Ahmedabad"},
    97: {"name": "Keshav", "risk": "Low", "city": "Kota"},
    98: {"name": "Monika", "risk": "Medium", "city": "Udaipur"},
    99: {"name": "Aditya", "risk": "High", "city": "Jaipur"},
    100: {"name": "Sakshi", "risk": "Low", "city": "Delhi"}
}

# Filter users by city and risk
@app.get("/user/{city}/{risk}")
def user(city: str, risk: str):

    users = [
        data for data in info.values()
        if data["city"].lower() == city.lower()
        and data["risk"].lower() == risk.lower()
    ]

    return {
        "city": city,
        "risk": risk,
        "count": len(users),
        "users": users
    }
