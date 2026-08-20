from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

@app.get("/")
def home():
    return{"name":"Bijay",
    "Roll no ":1}

@app.get("/secondpage")
def secondpage():
    return{"Name":"second page"}

@app.post("/postpage")
def register():
    return{"Message":"User created Successfully"}


class User(BaseModel):
    Name:str
    Age:int
    email:str

@app.post("/users")

def create_user(user:User):
    return{
        "message":"User created Succesfully",
        "user":user
    }


students = [
    {
        "id": 1,
        "name": "Bijay",
        "age": 22,
        "course": "BSc CSIT",
        "city": "Kathmandu"
    },
    {
        "id": 2,
        "name": "Ram",
        "age": 21,
        "course": "BCA",
        "city": "Lalitpur"
    },
    {
        "id": 3,
        "name": "Shyam",
        "age": 23,
        "course": "BSc CSIT",
        "city": "Bhaktapur"
    },
    {
        "id": 4,
        "name": "Sita",
        "age": 20,
        "course": "BIT",
        "city": "Kathmandu"
    },
    {
        "id": 5,
        "name": "Hari",
        "age": 24,
        "course": "BCA",
        "city": "Pokhara"
    }
]

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}

@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    city: str | None = None
):

    for student in students:

        if student["id"] == student_id:

            if city is None or student["city"].lower() == city.lower():
                return student

            return {"message": "Student is not from this city"}

    return {"message": "Student not found"}