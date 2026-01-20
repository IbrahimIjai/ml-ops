from fastapi import FastAPI, Path 
from pydantic import BaseModel

app = FastAPI()


students = {
    1: {"name": "Alice", "age": 20, "year":"2018"},
    2: {"name": "Bob", "age": 22 , "year":"2020"},
}

class Student(BaseModel):
    name:str
    age: int
    year: int

class UpdateStudent(BaseModel):
    name: str | None = None
    age: int | None = None
    year: int | None = None

@app.get("/")
def index():
    return {"Hello": "World"}

@app.get("/students/{student_id}")
def get_student(student_id: int = Path(..., description="The ID of the student to retrieve", gt=0)):
    return students[student_id]

# query params
# get student by name
@app.get("/student-by-name/")
def get_student_by_name(name: str | None = None):
    print("Name:", name,)
    for student_id in students:
        if students[student_id]["name"].lower() == name.lower():
            return students[student_id]
    return {"Error": "Student not found"}



# Combining path and query parameters
@app.get("/students/{student_id}/details")
def get_student_details(
    student_id: int = Path(..., description="The ID of the student to retrieve", gt=0),
    detail: str | None = None
):
    student = students.get(student_id)
    if not student:
        return {"Error": "Student not found"}
    
    if detail:
        return {detail: student.get(detail, "Detail not found")}
    
    return student

#  Request body and post method
@app.post("/create-student/")
def create_student(student: Student):
    student_id = len(students) + 1
    students[student_id] = student.dict()
    return students[student_id]

# Update student information, PUT method
@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"Error": "Student not found"}
    
    # Only update fields that were provided
    if student.name is not None:
        students[student_id]["name"] = student.name
    if student.age is not None:
        students[student_id]["age"] = student.age
    if student.year is not None:
        students[student_id]["year"] = student.year
    
    return students[student_id]

# Delete student
@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"Error": "Student not found"}
    
    del students[student_id]
    return {"Message": "Student deleted successfully"}