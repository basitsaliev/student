from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel

student_app = FastAPI()

model = joblib.load('lin_model.pkl')
scaler = joblib.load('scaler (1).pkl')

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
        1 if new_race == 'group B' else 0,
        1 if new_race == 'group C' else 0,
        1 if new_race == 'group D' else 0,
        1 if new_race == 'group E' else 0,
    ]

    new_parent = student_dict.pop('parent_education')
    parent1or_0 = [
        1 if new_parent == "bachelor's degree" else 0,
        1 if new_parent == 'high school' else 0,
        1 if new_parent == "master's degree" else 0,
        1 if new_parent == 'some college' else 0,
        1 if new_parent == 'some high school' else 0,
    ]

    new_lunch = student_dict.pop('lunch')
    lunch1or_0 = [
        1 if new_lunch == "standard" else 0,
    ]

    new_test = student_dict.pop('test_preparation')
    test1or_0 = [
        1 if new_test == "none" else 0,
    ]

    futures = list(student_dict.values()) + gender1or_0 + race1or_0 + parent1or_0 + lunch1or_0 + test1or_0

    scaled = scaler.transform([futures])
    print(model.predict(scaled))
    pred = model.predict(scaled)[0]
    return {'predict': round(pred, 2)}

if __name__ ==  '__main__':
    uvicorn.run(student_app, host="127.0.0.1", port=8000)