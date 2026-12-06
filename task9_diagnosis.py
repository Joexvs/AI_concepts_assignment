# TASK 9: Disease Diagnosis Program

# a. Welcome message
print("Welcome to Jeshi Hospital")
print("-" * 30)

# b. Capture patient details
name = input("Enter patient name: ")
gender = input("Enter gender: ")
age = int(input("Enter age: "))
residence = input("Enter place of residence: ")

# c. Capture two symptoms
print("\nSymptoms: fever, chills, abdominal pain, cough, chest pain,")
print("          frequent urination, excessive thirst")
symptom1 = input("Enter Symptom 1: ").strip().lower()
symptom2 = input("Enter Symptom 2: ").strip().lower()

# d. Match symptom pairs to a diagnosis (order of symptoms does not matter)
pair = {symptom1, symptom2}

if pair == {"fever", "abdominal pain"}:
    diagnosis = "Typhoid"
elif pair == {"fever", "chills"}:
    diagnosis = "Malaria"
elif pair == {"cough", "chest pain"}:
    diagnosis = "Pneumonia"
elif pair == {"frequent urination", "excessive thirst"}:
    diagnosis = "Diabetes"
else:
    # e. Unrecognized combination
    diagnosis = "Unrecognized symptom combination. Please see a doctor for a full checkup."

# f. Formatted output
print("\n" + "=" * 40)
print("        JESHI HOSPITAL DIAGNOSIS")
print("=" * 40)
print(f"Patient Name : {name}")
print(f"Gender       : {gender}")
print(f"Age          : {age}")
print(f"Residence    : {residence}")
print("-" * 40)
print(f"Symptom 1    : {symptom1}")
print(f"Symptom 2    : {symptom2}")
print(f"Diagnosis    : {diagnosis}")
print("=" * 40)
