
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Student Information
info = {
    101: {"name": "Rahul", "marks": 85, "attendance": 90},
    102: {"name": "Amit", "marks": 72, "attendance": 80},
    103: {"name": "Priya", "marks": 95, "attendance": 95},
    104: {"name": "Rohit", "marks": 35, "attendance": 60},
    105: {"name": "Neha", "marks": 65, "attendance": 75},
    106: {"name": "Arjun", "marks": 88, "attendance": 85},
    107: {"name": "Sneha", "marks": 45, "attendance": 55},
    108: {"name": "Vikas", "marks": 78, "attendance": 82},
    109: {"name": "Anjali", "marks": 92, "attendance": 98},
    110: {"name": "Karan", "marks": 30, "attendance": 40},
    111: {"name": "Deepak", "marks": 55, "attendance": 70},
    112: {"name": "Pooja", "marks": 81, "attendance": 88},
    113: {"name": "Mohit", "marks": 67, "attendance": 72},
    114: {"name": "Kavya", "marks": 99, "attendance": 96},
    115: {"name": "Sahil", "marks": 42, "attendance": 50},
    116: {"name": "Riya", "marks": 74, "attendance": 79},
    117: {"name": "Manish", "marks": 89, "attendance": 91},
    118: {"name": "Simran", "marks": 58, "attendance": 65},
    119: {"name": "Varun", "marks": 93, "attendance": 94},
    120: {"name": "Nisha", "marks": 38, "attendance": 45},
    121: {"name": "Aditya", "marks": 86, "attendance": 87},
    122: {"name": "Meena", "marks": 69, "attendance": 76},
    123: {"name": "Harsh", "marks": 77, "attendance": 83},
    124: {"name": "Isha", "marks": 96, "attendance": 99},
    125: {"name": "Gaurav", "marks": 48, "attendance": 58},
    126: {"name": "Tanya", "marks": 82, "attendance": 89},
    127: {"name": "Rajat", "marks": 63, "attendance": 70},
    128: {"name": "Muskan", "marks": 91, "attendance": 92},
    129: {"name": "Nitin", "marks": 25, "attendance": 35},
    130: {"name": "Ayesha", "marks": 73, "attendance": 78},
    131: {"name": "Abhishek", "marks": 84, "attendance": 86},
    132: {"name": "Divya", "marks": 59, "attendance": 68},
    133: {"name": "Akash", "marks": 97, "attendance": 95},
    134: {"name": "Payal", "marks": 44, "attendance": 52},
    135: {"name": "Rakesh", "marks": 76, "attendance": 81},
    136: {"name": "Komal", "marks": 87, "attendance": 90},
    137: {"name": "Suresh", "marks": 33, "attendance": 42},
    138: {"name": "Ananya", "marks": 94, "attendance": 97},
    139: {"name": "Tarun", "marks": 61, "attendance": 73},
    140: {"name": "Shreya", "marks": 79, "attendance": 84},
    141: {"name": "Varsha", "marks": 90, "attendance": 93},
    142: {"name": "Ajay", "marks": 52, "attendance": 63},
    143: {"name": "Mohan", "marks": 68, "attendance": 74},
    144: {"name": "Kirti", "marks": 98, "attendance": 99},
    145: {"name": "Yash", "marks": 41, "attendance": 51},
    146: {"name": "Ritu", "marks": 83, "attendance": 88},
    147: {"name": "Pankaj", "marks": 71, "attendance": 77},
    148: {"name": "Sonia", "marks": 95, "attendance": 96},
    149: {"name": "Varun", "marks": 29, "attendance": 39},
    150: {"name": "Mansi", "marks": 75, "attendance": 80},
    151: {"name": "Dev", "marks": 88, "attendance": 91},
    152: {"name": "Aarti", "marks": 57, "attendance": 66},
    153: {"name": "Kunal", "marks": 92, "attendance": 94},
    154: {"name": "Sakshi", "marks": 46, "attendance": 54},
    155: {"name": "Ravi", "marks": 80, "attendance": 85},
    156: {"name": "Jaya", "marks": 66, "attendance": 72},
    157: {"name": "Naveen", "marks": 99, "attendance": 98},
    158: {"name": "Swati", "marks": 37, "attendance": 48},
    159: {"name": "Pranav", "marks": 78, "attendance": 82},
    160: {"name": "Tina", "marks": 85, "attendance": 89},
    161: {"name": "Om", "marks": 53, "attendance": 62},
    162: {"name": "Geeta", "marks": 91, "attendance": 95},
    163: {"name": "Rohan", "marks": 70, "attendance": 75},
    164: {"name": "Nidhi", "marks": 96, "attendance": 97},
    165: {"name": "Aman", "marks": 32, "attendance": 41},
    166: {"name": "Priti", "marks": 82, "attendance": 87},
    167: {"name": "Sanjay", "marks": 64, "attendance": 71},
    168: {"name": "Ira", "marks": 89, "attendance": 92},
    169: {"name": "Chirag", "marks": 49, "attendance": 57},
    170: {"name": "Rashmi", "marks": 74, "attendance": 79},
    171: {"name": "Jay", "marks": 93, "attendance": 96},
    172: {"name": "Mira", "marks": 56, "attendance": 64},
    173: {"name": "Nikhil", "marks": 87, "attendance": 90},
    174: {"name": "Alka", "marks": 39, "attendance": 49},
    175: {"name": "Kabir", "marks": 81, "attendance": 86},
    176: {"name": "Reena", "marks": 68, "attendance": 73},
    177: {"name": "Vivek", "marks": 97, "attendance": 98},
    178: {"name": "Tara", "marks": 43, "attendance": 53},
    179: {"name": "Sameer", "marks": 76, "attendance": 81},
    180: {"name": "Gita", "marks": 90, "attendance": 94},
    181: {"name": "Ankit", "marks": 62, "attendance": 70},
    182: {"name": "Rani", "marks": 84, "attendance": 88},
    183: {"name": "Parth", "marks": 28, "attendance": 38},
    184: {"name": "Asha", "marks": 95, "attendance": 97},
    185: {"name": "Dhruv", "marks": 72, "attendance": 78},
    186: {"name": "Maya", "marks": 86, "attendance": 91},
    187: {"name": "Laksh", "marks": 51, "attendance": 60},
    188: {"name": "Esha", "marks": 98, "attendance": 99},
    189: {"name": "Ramesh", "marks": 34, "attendance": 44},
    190: {"name": "Kriti", "marks": 79, "attendance": 84},
    191: {"name": "Arnav", "marks": 89, "attendance": 93},
    192: {"name": "Suman", "marks": 47, "attendance": 56},
    193: {"name": "Tejas", "marks": 94, "attendance": 96},
    194: {"name": "Naina", "marks": 67, "attendance": 74},
    195: {"name": "Shivam", "marks": 83, "attendance": 87},
    196: {"name": "Preeti", "marks": 55, "attendance": 65},
    197: {"name": "Rudra", "marks": 92, "attendance": 95},
    198: {"name": "Ishita", "marks": 40, "attendance": 50},
    199: {"name": "Keshav", "marks": 77, "attendance": 82},
    200: {"name": "Diya", "marks": 99, "attendance": 98}
}


# Home route
@app.get("/")
def home():
    return {
        "INFORMATION": info
    }


# Get student details by roll number
@app.get("/info/{info_id}")
def student(info_id: int):

    if info_id not in info:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    profile = info[info_id]

    return {
        "name": profile["name"],
        "marks": profile["marks"],
        "attendance": profile["attendance"]
    }
