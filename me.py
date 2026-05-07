print("Community Health Monitoring System Code")



#Input

name= input("Enter patient name: ")

age=int(input("Enter age: "))

gender=input("Enter gender: ")

symptom1 = input("Enter first symptom: ").lower().strip()

symptom2 = input("Enter second symptom: ").lower().strip()

#Validation

if age <= 0:

    print("Invalid age")

else:

#Processing (Diagnosis)

  if ("fever" in [symptom1, symptom2]) and ("headache" in [symptom1, symptom2]):

    diagnosis = "Malaria"

  elif ("cough" in [symptom1, symptom2]) and ("fever" in [symptom1, symptom2]):

       diagnosis = "Flu"

  else:
       diagnosis= "Unknown illness"

#Output

print("\n- Patient Record --")

print("Name:", name)

print("Age:", age)

print("Gender:", gender)

print("Diagnosis:", diagnosis)