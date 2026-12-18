# TASK 2: DISEASE DIAGNOSIS PROGRAM
# Amani Medical Centre
# Display the welcome message
print("Welcome to Amani Medical Centre")

#Capture the patient's details
name = input("Enter patient's name: ")
gender = input("Enter gender: ")
age = int(input("Enter age: "))
residence = input("Enter place of residence: ")

#Capture two symptoms
symptom1 = input("Enter symptom 1: ").lower()
symptom2 = input("Enter symptom 2: ").lower()

# Determine the possible diagnosis
if (symptom1 == "vomiting" and symptom2 == "diarrhea") or (symptom1 == "diarrhea" and symptom2 == "vomiting"):
    diagnosis = "Typhoid"

elif (symptom1 == "vomiting" and symptom2 == "fever") or (symptom1 == "fever" and symptom2 == "vomiting"):
    diagnosis = "Malaria"

elif (symptom1 == "chest pain" and symptom2 == "wheezing sound") or (symptom1 == "wheezing sound" and symptom2 == "chest pain"):
    diagnosis = "Pneumonia"

elif (symptom1 == "frequent urination" and symptom2 == "fluctuations of sugar levels") or (symptom1 == "fluctuations of sugar levels" and symptom2 == "frequent urination"):
    diagnosis = "Diabetes"

else:
    diagnosis = "No matching diagnosis found"

# Display the patient details and possible diagnosis
print("\n PATIENT DETAILS ")
print("Patient's name:", name)
print("Gender:", gender)
print("Age:", age)
print("Place of residence:", residence)
print("Symptom 1:", symptom1)
print("Symptom 2:", symptom2)
print("Possible diagnosis:", diagnosis)
print("Thank you for using Amani Medical Centre's diagnostic program. Please consult a healthcare professional for further evaluation and treatment. ")