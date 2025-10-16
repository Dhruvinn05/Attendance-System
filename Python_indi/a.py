import csv
import matplotlib.pyplot as plt

students = []
student_dict = {}
lecture_dict = {}
subject=[]
subject_dict={}

class Lecture:

    def add_lecture(self):
        sub=int(input("How Many Subject Do You Have : "))
        for i in range(sub):
            sub_name=input("Enter Subject Name : ").upper()
            subject.append(sub_name)
            subject_dict[sub_name] = 0
        subject_dict["TOTAL"] = 0
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        no_lec = int(input("How Many Lecture Conducted In Day : "))

        for day in days:
            lecture_dict[day] = [input(f"Enter lecture for {day}, Period {i+1}: ").upper() for i in range(no_lec)]

        with open("lecture_schedule.csv", "w", newline="") as file:
            writer = csv.writer(file)

            header = ["Day"] + [f"Period {i+1}" for i in range(no_lec)]
            writer.writerow(header)

            for day, lectures in lecture_dict.items():
                writer.writerow([day] + lectures)
class StudentData(Lecture):

    def add_student(self): 

        print("Choose an option:")
        print("1. Manually add students")
        print("2. Import students from CSV file")
        choice = input("Enter choice (1 or 2): ")

        if choice == '1':
            num_students = int(input("Enter the number of students: "))
            for i in range(num_students):
                name = input("Enter student name: ")
                roll_no = input("Enter roll number: ")
                email = input("Enter your Email: ")
                if email.endswith(".com") and "@" in email:
                    pass
                else:
                    return
                enrollment_no = input("Enter enrollment number: ")
                if len(enrollment_no)==8 and enrollment_no.isdigit():
                    pass
                else:
                    print("EnrollMent Number must be 8 digit")
                    return
                mobile_no = input("Enter mobile number: ")
                if len(mobile_no)==10 and mobile_no.isdigit():
                    pass
                else:
                    print("Mobile Number must be 8 digit")
                    return

                student_data = {
                    "Name": name,
                    "Roll Number": roll_no,
                    "Email": email,
                    "Enrollment Number": enrollment_no,
                    "Mobile Number": mobile_no
                }

                students.append(student_data)
                student_dict[roll_no] = {subj: [0,0,0] for subj in subject}
                student_dict[roll_no]["TOTAL"] = [0,0,0] 
            Student.save_students_to_csv(self)

        elif choice == '2':
            file_name = input("Enter CSV file name (with .csv extension): ")
            try:
                with open(file_name, "r") as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        students.append(row)
                        student_dict[row['Roll Number']] = {subj: [0,0,0] for subj in subject}
                        student_dict[row['Roll Number']]["TOTAL"] = [0,0,0] 
                print(f"Data imported successfully from {file_name}")
                Student.save_students_to_csv(self) 
            except FileNotFoundError:
                print("Error: File not found.")
        
        else:
            print("Invalid choice. Please select 1 or 2.")
            
    def save_students_to_csv(self):
        file_name = "data.csv"

        with open(file_name, "w", newline="") as file:
            fieldnames = ["Name", "Roll Number", "Email", "Enrollment Number", "Mobile Number"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            writer.writerows(students)

    def print_students(self):

        if not students:
            print("No students to display.")
            return

        col_widths = [20, 12, 25, 18, 15] 

        headers = ["Name", "Roll Number", "Email", "Enrollment Number", "Mobile Number"]
        header_row = "".join(headers[i].ljust(col_widths[i]) for i in range(len(headers)))
        
        print("\nStudent List:\n")
        print(header_row)
        print("-" * sum(col_widths)) 

        for student in students:
            row = "".join([
                student["Name"].ljust(col_widths[0]),
                student["Roll Number"].ljust(col_widths[1]),
                student["Email"].ljust(col_widths[2]),
                student["Enrollment Number"].ljust(col_widths[3]),
                student["Mobile Number"].ljust(col_widths[4])
            ])
            print(row)
class Attendance(StudentData):

    def take_attendance(self):

        absentees_data = []
        day = input("Enter Day: ").capitalize()  
        lectures = lecture_dict.get(day, [])
        for subj in lectures:
            if subj in subject_dict:
                subject_dict[subj] += 1
        subject_dict["TOTAL"] = sum(subject_dict.values())-subject_dict.get("TOTAL")

        header = [sub for sub in subject]+["TOTAL"]

        with open("lecture.csv",mode="w",newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            row=[value for value in subject_dict.values()]
            writer.writerow(row)
        
        num_lectures = len(lecture_dict.get(day, []))
        for i in range(0, num_lectures):
            absentees_count = int(input(f"\nEnter the number of absentees for Lecture {i+1}: "))
            
            roll_numbers = []
            
            for j in range(absentees_count):
                roll_number = input(f"Enter roll number of absent student {j+1}: ")
                roll_numbers.append(roll_number)
            
            absentees_data.append(roll_numbers)

        for i in range(len(absentees_data)):
            for rollno,data in student_dict.items():
                if rollno not in absentees_data[i]:
                    student_dict[rollno][lectures[i]][0]+=1
                    student_dict[rollno][lectures[i]][1]+=1
                    student_dict[rollno][lectures[i]][2]=(student_dict[rollno][lectures[i]][0] / student_dict[rollno][lectures[i]][1]) * 100
                    student_dict[rollno]['TOTAL'][0]+=1
                    student_dict[rollno]['TOTAL'][1]+=1
                    student_dict[rollno]['TOTAL'][2]=(student_dict[rollno]['TOTAL'][0] / student_dict[rollno]['TOTAL'][1]) * 100
                else:
                    student_dict[rollno][lectures[i]][1]+=1
                    student_dict[rollno][lectures[i]][2]=(student_dict[rollno][lectures[i]][0] / student_dict[rollno][lectures[i]][1]) * 100
                    student_dict[rollno]['TOTAL'][1]+=1
                    student_dict[rollno]['TOTAL'][2]=(student_dict[rollno]['TOTAL'][0] / student_dict[rollno]['TOTAL'][1]) * 100
        header = ["Name", "Roll Number"] + [sub.upper() for sub in subject] + ["TOTAL"]
        with open("Attendence.csv", mode="w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(header)

            for rollno, data in student_dict.items():
                for i in range(len(students)):
                    if students[i]['Roll Number']==rollno:
                        name=students[i]['Name']
                writer.writerow([name]+[rollno] + list(data.values()))

        print("Student-wise Attendance:", student_dict)
    
    def update_attendance(self):
        roll_no = input("Enter Roll Number: ")
        
        if roll_no not in student_dict:
            print("Error: Roll Number not found.")
            return

        subject_name = input("Enter the subject to update attendance for: ").upper()

        if subject_name not in subject:
            print("Error: Subject not found.")
            return

        try:
            new_attended = int(input("Enter new attended classes: "))
            new_total = student_dict[roll_no][subject_name][1]

            if new_total < new_attended:
                print("Error: Attended classes cannot be more than total classes.")
                return

            # Update the attendance in dictionary
            student_dict[roll_no][subject_name][0] = new_attended
            student_dict[roll_no][subject_name][1] = new_total
            student_dict[roll_no][subject_name][2] = round((new_attended / new_total) * 100, 2) if new_total > 0 else 0

            # Recalculate Total attendance
            total_attended = sum(student_dict[roll_no][subj][0] for subj in subject)
            total_classes = sum(student_dict[roll_no][subj][1] for subj in subject)

            student_dict[roll_no]['TOTAL'][0] = total_attended
            student_dict[roll_no]['TOTAL'][1] = total_classes
            student_dict[roll_no]['TOTAL'][2] = round((total_attended / total_classes) * 100, 2) if total_classes > 0 else 0

           # Update the CSV file
            header = ["Name", "Roll Number"] + [sub.upper() for sub in subject] + ["TOTAL"]
            with open("Attendence.csv", mode="w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(header)

                for rollno, data in student_dict.items():
                    for i in range(len(students)):
                        if students[i]['Roll Number'] == rollno:
                            name = students[i]['Name']
                    writer.writerow([name] + [rollno] + list(data.values()))

            print("CSV file updated successfully!")

        except ValueError:
            print("Error: Please enter valid numbers for attendance.")

    def print_att(self):
        header = ["Name", "Roll Number"] + [subj.upper() for subj in subject] + ["TOTAL"]
        col_widths = [12, 12] + [18] * len(subject) + [18]

        print("\n" + "".join(h.ljust(col_widths[i]) for i, h in enumerate(header)))  
        print("-" * (sum(col_widths)-5))  

        for roll_no, attendance in student_dict.items():
            for i in range(len(students)):
                    if students[i]['Roll Number']==roll_no:
                        name=students[i]['Name']

            row = [name,roll_no] + [f"{attendance[subj][0]}/{attendance[subj][1]} ({attendance[subj][2]}%)" for subj in subject] + [f"{attendance['TOTAL'][0]}/{attendance['TOTAL'][1]} ({attendance['TOTAL'][2]}%)"]
            
            print("".join(row[i].ljust(col_widths[i]) for i in range(len(row))))


class Student(Attendance):

    def print_details(self,emailid):
        for i in range(len(students)):
            if students[i]['Email']==emailid:
                print("Name :",students[i]['Name'])                                                      
                print("Roll Number :",students[i]['Roll Number'])                                                      
                print("Email Id :",students[i]['Email'])                                                      
                print("Enroll Number :",students[i]['Enrollment Number'])                                                      
                print("Name :",students[i]['Mobile Number'])
                return 
        print("Error: No student found with this Email ID.")  

    def print_attendance(self, emailid):
        roll_no = None
        for student in students:
            if student['Email'] == emailid:
                roll_no = student['Roll Number']
                break

        if roll_no is None:
            print("Error: No student found with this Email ID.")
            return

        if roll_no not in student_dict:
            print("Error: Attendance record not found for this student.")
            return

        print("\nAttendance Details for Roll Number:", roll_no)
        for subject_name, data in student_dict[roll_no].items():
            attended, total, percentage = data
            print(f"{subject_name}: {attended}/{total} ({percentage}%)")

    def Attendence_stats(self, emailid):
        roll_no = None

        for student in students:
            if student['Email'] == emailid:
                roll_no = student['Roll Number']
                break

        if roll_no is None:
            print("Error: No student found with this Email ID.")
            return

        if roll_no not in student_dict:
            print("Error: Attendance record not found for this student.")
            return
        
        subjects = []
        percentages = []
        colors = []

        for subject_name, data in student_dict[roll_no].items():
            attended, total, percentage = data
            subjects.append(subject_name)
            percentages.append(percentage)

            # Set color based on attendance percentage
            if percentage < 75:
                colors.append('red')  # Below 75% -> RED
            else:
                colors.append('green')  # 75% and above -> GREEN

        # Create Bar Chart
        plt.figure(figsize=(10, 6))
        plt.bar(subjects, percentages, color=colors)

        # Add labels and title
        plt.xlabel("Subjects")
        plt.ylabel("Attendance Percentage")
        plt.title(f"Attendance Report for Roll No: {roll_no}")
        plt.ylim(0, 100)  # Set limit from 0 to 100%

        # Show the plot
        plt.show()
    
    def signup(self):
        email = input("Enter your Email: ")
        if email.endswith(".com") and "@" in email:
            pass
        else:
            return
        password = input("Enter your Password: ")
        if len(password)==6:
            pass
        else:
            print("Password must be 6 digit")
            return
        try:
            with open("users.csv", "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row["Email"] == email:
                        print("Error: Email already registered!")
                        return
        except FileNotFoundError:
            pass  

        with open("users.csv", "a", newline="") as file:
            fieldnames = ["Email", "Password"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if file.tell() == 0:
                writer.writeheader()

            writer.writerow({"Email": email, "Password": password})

        print("Sign-up successful! You can now log in.")

    def signin(self,type):
        email = input("Enter your Email: ")
        if email.endswith(".com") and "@" in email:
            pass
        else:
            return
        password = input("Enter your Password: ")
        if len(password)==6:
            pass
        else:
            print("Password must be 6 digit")
            return
        if type=='student':
            try:
                with open("users.csv", "r", newline="") as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if row["Email"] == email and row["Password"] == password:
                            print(f"Login successful!") 
                            return email
                print("Error: Invalid Email or Password.")
                return None
            except FileNotFoundError:
                print("Error: No registered users found. Please sign up first.")
                return None
        if type=='faculty':
            f_email="authority@mail.ljku.edu.in"
            f_password="Authority@LJ"
            if email==f_email and password==f_password:
                print("Login successful!")
            else:
                print("Error: Invalid Email or Password.")
        
def main():
    a=Student()
    print("You Want To Restore Your Data From File :")
    check = input("Yes Or No :").lower()
    if check == "yes":
        csv_to_dict()
    else:
        print("Your Data Didn't Restored.")

    while True:
        print("1.SignUp\n2.SignIn\n3.Exit")
        choice = input("Enter your choice :")
        if choice == '1':
            while True:
                print("1.Signup As Student\n2.Exit")
                choice1 = input("Enter your choice :")
                if choice1 == '1':
                    a.signup()
                elif choice1 == '2':
                    break
                else:
                    print("Enter Valid Input!")
        elif choice == '2':
            while True:
                print("1.SignIn As Faculty\n2.SignIn As Student\n3.Exit")
                choice2 = input("Enter your choice :")
                if choice2 == '1':
                    a.signin('faculty')
                    while True:
                        print("1.Add Lecture\n2.Add Student\n3.Student Details\n4.Take Attendence\n5.Update Attendence\n6.Attendence Details\n7.Exit")
                        choice3 = input("Enter your choice :")
                        if choice3 == '1':
                            a.add_lecture()
                        elif choice3 == '2':
                            a.add_student()
                        elif choice3 == '3':
                            a.print_students()
                        elif choice3 == '4':
                            a.take_attendance()
                        elif choice3 == '5':
                            a.update_attendance()
                        elif choice3 == '6':
                            a.print_att()
                        elif choice3 == '7':
                            break
                        else:
                            print("Enter Valid Input!")
                elif choice2 == '2':
                    email_id=a.signin('student')
                    while True:
                        print("1.Your Details\n2.Attendence stats\n3.Attendence Details\n4.Exit")
                        choice4 = input("Enter your choice :")
                        if choice4 == '1':
                            a.print_details(email_id)
                        elif choice4 == '2':
                            a.Attendence_stats(email_id)
                        elif choice4 == '3':
                            a.print_attendance(email_id)
                        elif choice4 == '4':
                            break
                        else:
                            print("Enter Valid Input!")
                elif choice2 == '3':
                    break
                else:
                    print("Enter Valid Input!")
        elif choice == '3':
            print("Thank You..")
            break
        else:
            print("Enter Valid Input!")

def csv_to_dict():
    with open("Attendence.csv", mode="r") as file:
        reader = csv.reader(file)
        header = next(reader) 
        
        for row in reader:
            roll_no = row[1]  
            student_dict[roll_no] = {}

            for i in range(2, len(header)): 
                subject = header[i]
                values = row[i].strip("[]").split(", ") 
                student_dict[roll_no][subject] = [int(values[0]), int(values[1]), float(values[2])]

    with open("student.csv", mode="r") as file:
        reader = csv.DictReader(file) 
        for row in reader:
            data_dict = {
                "Name": row["Name"],
                "Roll Number": row["Roll Number"],
                "Email": row["Email"],
                "Enrollment Number": row["Enrollment Number"],
                "Mobile Number": row["Mobile Number"]
            }
            students.append(data_dict)

    with open("lecture_schedule.csv", mode="r") as file:
        reader = csv.reader(file)
        next(reader) 

        for row in reader:
            day = row[0]  
            periods = row[1:] 
            lecture_dict[day] = periods  

    with open("lecture.csv", mode="r") as file:
        reader = csv.reader(file)
        header = next(reader)  
        values = next(reader)  

        subject = [h for h in header if h != "TOTAL"]
        subject_dict = {header[i]: int(values[i]) for i in range(len(header))}

if __name__ == "__main__":
    main()
