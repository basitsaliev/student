from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel

student_app = FastAPI()

model = joblib.load('lin_model.pkl')
scaler = joblib.load('scaler (1).pkl')


classd = ['group B', 'group C', 'group D', 'group E']

pfrent_class = ["bachelor's degree", 'high school', "master's degree", 'some college', 'some high school']

lunch = ['standard']

non = ['none']

class StudentShema(BaseModel):
    gender: str
    race_ethnicity: str
    parent_education: str
    lunch: str
    test_preparation: str
    math_score: int
    reading_score: int

@student_app.post('/student/')
async def predict(student: StudentShema):
    student_dict  = student.dict()

    new_gender = student_dict.pop('gender')
    gender1or_0 =  [
        1 if new_gender == 'male' else 0,
    ]

    new_race = student_dict.pop('race_ethnicity')
    race1or_0 = [
        1 if new_race == i else 0 for i in classd
    ]

    new_parent = student_dict.pop('parent_education')
    parent1or_0 = [
        1 if new_parent == i else 0 for i in pfrent_class
    ]

    new_lunch = student_dict.pop('lunch')
    lunch1or_0 = [
        1 if new_lunch == i else 0 for i in lunch
    ]

    new_test = student_dict.pop('test_preparation')
    test1or_0 = [
        1 if new_test == i else 0 for i in non
    ]

    futures = list(student_dict.values()) + gender1or_0 + race1or_0 + parent1or_0 + lunch1or_0 + test1or_0

    scaled = scaler.transform([futures])
    print(model.predict(scaled))
    pred = model.predict(scaled)[0]
    return {'predict': round(pred, 2)}

# model = joblib.load('lo_model.pkl')
# scaler = joblib.load('scalerd.pkl')
#
# person_app = FastAPI()
#
#
# support = ['No phone service', 'Yes']
# internetservice = ['Fiber optic', 'No']
# online = ['No internet service', 'Yes']
# contact = ['One year', 'Two year']
#
#
#
#
# class PersonSchema(BaseModel):
#     InternetService:str
#     OnlineSecurity:str
#     TechSupport: str
#     Contract:str
#
#
# @person_app.post('/person/')
# async def predict(person: PersonSchema):
#     person_dict  = person.dict()
#
#     new_internetService = person_dict.pop('InternetService')
#     internetservice1or_0 = [
#         1 if new_internetService == i else 0 for i in internetservice
#     ]
#
#     new_onlineSecurity = person_dict.pop('OnlineSecurity')
#     onlineSecurity1or_0 = [
#         1 if new_onlineSecurity == i else 0 for i in  online
#     ]
#
#     new_contact = person_dict.pop('Contract')
#     contact1or_0 = [
#         1 if new_contact == i else 0 for i in contact
#     ]
#
#     new_Tenure = person_dict.pop('TechSupport')
#     tenure1or_0 = [
#         1 if new_Tenure == i else 0 for i in support
#     ]
#
#     futures = (list(person_dict.values())+ internetservice1or_0 + onlineSecurity1or_0 + contact1or_0 + tenure1or_0)
#     scalej = scaler.transform([futures])
#     preg =model.predict(scalej)
#     prediction = int(preg[0])
#     preh = "Yes" if prediction == 1 else "No"
#     return {"person": preh}








if __name__ ==  '__main__':
    uvicorn.run(student_app, host="127.0.0.1", port=8000)