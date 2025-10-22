import os
from Projeto.view.validators import parse_biological_gender, parse_birthdate, parse_height, parse_name, parse_weight
from Projeto.view.Info_patitent import get_name, get_birthdate, get_height, get_weight, get_biological_gender # type: ignore

def get_info():
    patient_info = {}
    os.system('cls' if os.name == 'nt' else 'clear')
    print('CADASTRO DE PACIENTE:')
    patient_info['name'] = get_name()
    patient_info['birthdate'] = get_birthdate()
    patient_info['height'] = get_height()
    patient_info['weight'] = get_weight()
    patient_info['biological_gender'] = get_biological_gender()
    return patient_info

