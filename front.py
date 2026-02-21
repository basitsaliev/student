import streamlit as st
import requests

st.title('Student Profile')

api_url = 'http://127.0.0.1:8000/student'

gender = st.selectbox('Пол', ['male', 'female'])
race_ethnicity = st.selectbox('класс', ['group A','group B', 'group C', 'group D', 'group E'])
parent_education = st.selectbox('parent', ["bachelor's degree", 'high school', "master's degree", 'some college', 'some high school', "associate's degree"])
lunch = st.selectbox('lunch', ['standard', 'free/reduced'])
test_preparation = st.selectbox('test_preparation', ['none', 'completed'])
math_score = st.number_input('math_score', 0, 1000)
reading_score = st.number_input('reading_score', 0, 1000)

student_app = {
    'gender': gender,
    'race_ethnicity': race_ethnicity,
    'parent_education': parent_education,
    'lunch': lunch,
    'test_preparation': test_preparation,
    'math_score': math_score,
    'reading_score': reading_score,
}

if st.button('проверка'):
    try:
        sp = requests.post(api_url, json=student_app, timeout=10)
        if sp.status_code == 200:
            result = sp.json()
            st.json(result)
        else:
            st.error(f'Ошибка: {sp.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось потключитья к API')


# import streamlit as st
# import requests
#
# st.title('Person Profile')
#
# api_url = 'http://127.0.0.1:8000/person/'
#
#
# InternetService = st.selectbox('InternetService', ['DSL', 'Fiber optic'])
# OnlineSecurity = st.selectbox('OnlineSecurity',['No', 'Yes'])
# TechSupport = st.selectbox('TechSupport', ['No', 'Yes'])
# Contract = st.selectbox('Contract', ['Month-to-month', 'One year'])
#
# person = {
#     'InternetService': InternetService,
#     'OnlineSecurity': OnlineSecurity,
#     'TechSupport': TechSupport,
#     'Contract': Contract
# }
#
# if st.button('проверка'):
#     try:
#         answer = requests.post(api_url, json=person, timeout=10)
#         if answer.status_code == 200:
#             result = answer.json()
#             st.json(result)
#         else:
#             st.error(f'Ошибка: {answer.status_code}')
#     except requests.exceptions.RequestException:
#         st.error(f'Не удалось потключитья к API')
#
#
