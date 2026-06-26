from fastapi import FastAPI

app=FastAPI()



student_details={
    1:{
        "Name":"Sweatha", "Age":19, "Dept":"AI&DS"
    },

    2:{
        "Name":"Sweetha","Age":18,"Dept":"CSE"
    },
    3:{
        "Name":"Kavindra","Age":20,"Dept":"ECE"
    },
    4:{
        "Name":"Harishma","Age":18,"Dept":"IOT"
    }
}

@app.get("/student/{id}")

def get_student(id:int):


    return {"data":student_details.get(id,{"msg":"data not found"})}






