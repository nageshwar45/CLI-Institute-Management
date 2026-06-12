import time
from fpdf import FPDF

courses_list = ["python","java","cpp","c"]
trainers_tuple = ("Rajwardhan sir","Bramha sir","Khan sir")
technologies_set = {"AIML","DS","FullStack","Django","Angular"}
student_dict = {"Laxman Khairnar":[1234567890,"python","Rajwardhan sir","AIML"],"Piyush Mahajan":[9876543210,"java","Khan sir","DS"]}

str_head = """
      *********************************
      || Institute Management System ||
      *********************************
"""
for i in str_head:
    print(i,end="",flush=True)
    time.sleep(0.02)
print("")

while True:
    print("")
    print("")
    str1 = "🧑‍🎓👨‍💻 Operations & Features :-"
    for i in str1:
        print(i,end="",flush=True)
        time.sleep(0.05)
    print("")
    print("1️⃣ . Add Student")
    print("2️⃣ . Update Student")
    print("3️⃣ . Delete Student")
    print("4️⃣ . Search Student")
    print("5️⃣ . Display All Students")
    print("6️⃣ . Count Students (course-wise)")
    print("7️⃣ . find Student Learning Python")
    print("8️⃣ . Show unique Technologies")
    print("9️⃣ . Generate Report - PDF")
    print("🔟 . Exit")
    choice = int(input("Enter Choice:"))
    match choice:
        case 1:
            print("Enter Details -")
            name = input("Enter Student Name:")
            print("")
            print("""
            Available Courses -
                1️⃣ . python 
                2️⃣ . java
                3️⃣ . cpp
                4️⃣ . c""")
            selected_course = input("Enter Selected Course:")
            if selected_course not in courses_list:
                print("Course is unavailable!!")
                continue
            print("""
            Available Technologies -
                1️⃣ . AIML
                2️⃣ . DS
                3️⃣ . FullStack
                4️⃣ . Django
                5️⃣ . Angular""")
            selected_tech = input("Enter Selected Technology:")
            if selected_tech not in technologies_set:
                print("Technology is unavailable!!")
                continue
            print("""
            Available Trainers -
                1️⃣ . Rajwardhan sir 
                2️⃣ . Khan sir
                3️⃣ . Bramha sir""")
            selected_trainer = input("Enter Selected Trainer:")
            if selected_trainer not in trainers_tuple:
                print("Trainer is unavailable!!")
                continue
            mobile_num = int(input("Enter Mobile Number:"))
            student = {name:[mobile_num,selected_course,selected_trainer,selected_tech]}
            student_dict.update(student)
            str_add = "✅ Student Added Successfully!!👨‍💻"
            for i in str_add:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
        case 2:
            update_name = input("Enter Student Name:")
            print("""
                1️⃣ . Mobile Number
                2️⃣ . Course 
                3️⃣ . Trainer
                4️⃣ . Technology""")
            update_choice = int(input("Enter Choice That you want to update:"))
            detail = student_dict.get(update_name)
            match update_choice:
                case 1:
                    mo_no = int(input("Enter Mobile Number To Update:"))
                    detail[0] = mo_no
                case 2:
                    print("""
                    Available Courses -
                        1️⃣ . python 
                        2️⃣ . java
                        3️⃣ . cpp
                        4️⃣ . c""")
                    update_course = input("Enter Name of Course To update:")
                    if update_course not in courses_list:
                        print("Course is unavailable!!")
                        continue
                    detail[1] = update_course
                case 3:
                    print("""
                    Available Trainers -
                        1️⃣ . Rajwardhan sir 
                        2️⃣ . Khan sir
                        3️⃣ . Bramha sir""")
                    update_trainer = input("Enter Trainer Name:")
                    if update_trainer not in trainers_tuple:
                        print("Trainer is unavailable!!")
                        continue
                    detail[2] = update_trainer
                case 4:
                    print("""
                    Available Technologies -
                        1️⃣ . AIML
                        2️⃣ . DS
                        3️⃣ . FullStack
                        4️⃣ . Django
                        5️⃣ . Angular""")
                    update_tech = input("Enter Technology:")
                    if update_tech not in technologies_set:
                        print("Technology is unavailable!!")
                        continue
                    detail[3] = update_tech
                case _:
                    print("Invalid choice!!")
            updated = {update_name:detail}
            student_dict.update(updated)
            str_update = "✅ Student Detail Updated!!👨‍💻🧑‍🎓"
            for i in str_update:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
        case 3:
            delete_name = input("Enter Student Name To Delete:")
            student_dict.pop(delete_name)
            str_delete = "✅ Student - "+delete_name+" Deleted Successfully!!🗑️"
            for i in str_delete:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
        case 4:
            search_name = input("Enter Name to Search:")
            print("Student Details -")
            print(search_name,":",student_dict.get(search_name))
            str_search = "✅ Student Fetched Successfully!!"
            for i in str_search:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
        case 5:
            print("")
            str_info = "All Student Info :-"
            for i in str_info:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
            print("Student Name      Mobile No.   Course   Trainer      Technology")
            for i in student_dict:
                s = student_dict.get(i)
                print(i,":",s[0]," ",s[1]," ",s[2],"",s[3])
        case 6:
            py_count = 0
            java_count = 0
            cpp_count = 0
            c_count = 0
            for i in student_dict:
                stud_list1 = student_dict.get(i)
                if stud_list1[1] == "python":
                    py_count += 1
                elif stud_list1[1] == "java":
                    java_count += 1
                elif stud_list1[1] == "cpp":
                    cpp_count += 1
                elif stud_list1[1] == "c":
                    c_count += 1
            print(f"""
                  👍 Course Wise Students Count :-
                  python -{py_count}
                  java -{java_count}
                  cpp -{cpp_count}
                  c -{c_count}""")
        case 7:
            str_l = "🧑‍🎓 Students Learning Python :-"
            for i in str_l:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
            for i in student_dict:
                if "python" in student_dict.get(i):
                    print(i,":",student_dict.get(i))
        case 8:
            str_tech = "⚙️ Technologies used by Students :-"
            for i in str_tech:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
            unique_tech = {""}
            for i in student_dict:
                info = student_dict.get(i)
                unique_tech.add(info[3])
            unique_tech.remove("")
            print(unique_tech)
        case 9:
            stud_name = input("Enter Name of Student:")
            stud_list = student_dict.get(stud_name)
            print("")
        
            pdf = FPDF()
            pdf.add_page()

            # --- 1. Attractive Header Banner ---
            # set_fill_color(R, G, B) sets the background color
            pdf.set_fill_color(41, 128, 185)  # A nice professional blue
            pdf.set_text_color(255, 255, 255) # White text
            pdf.set_font("helvetica", style="B", size=22)

            # fill=True tells FPDF to paint the background blue
            pdf.cell(0, 15, " STUDENT REPORT ", ln=True, align="C", fill=True)
            pdf.ln(8)

            # --- 2. Date Section ---
            pdf.set_text_color(100, 100, 100) # Dark gray text for the date
            pdf.set_font("helvetica", style="I", size=11) # 'I' for Italic
            pdf.cell(0, 10, "Date: 11 JUN 26", ln=True, align="R") # Right-aligned looks cleaner
            pdf.ln(10)

            # --- 3. Student Details (Using a loop for clean styling) ---
            student_data = [
                ("Student Name :", stud_name),
                ("Course :", stud_list[1]),
                ("Trainer :", stud_list[2]),
                ("Technology :", stud_list[3]),
                ("Mobile No. :", stud_list[0])
            ]

            for label, value in student_data:
                # LABEL FORMATTING (Bold, Dark Gray)
                pdf.set_font("helvetica", style="B", size=12)
                pdf.set_text_color(70, 70, 70) 
                pdf.cell(45, 10, label, ln=False, align="R")
                
                # VALUE FORMATTING (Regular, Black, Light Gray Background)
                pdf.set_font("helvetica", size=12)
                pdf.set_text_color(0, 0, 0)
                pdf.set_fill_color(245, 245, 245) # Very light gray for the value box
                
                # Notice fill=True here to highlight the data
                pdf.cell(80, 10, f"  {value}", ln=True, align="L", fill=True)
                pdf.ln(3) # Small gap between rows

            # --- 4. Decorative Footer Line ---
            pdf.ln(10)
            pdf.set_draw_color(41, 128, 185) # Blue line to match the header
            pdf.set_line_width(1)
            # Draw a line from (x=10, y=current_position) to (x=200, y=current_position)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())

            # --- 5. Save ---
            pdf.output(f"{stud_name}_report.pdf")
            str_gen = "✅ PDF Generated Successfully , CHECK IN YOUR FOLDER ✅!!"
            for i in str_gen:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
        case 10:
            str_exit = "🙏👍 Thanks For Using INSTITUTE MANAGEMENT SYSTEM Developed By NAGESHWAR PATIL"
            for i in str_exit:
                print(i,end="",flush=True)
                time.sleep(0.05)
            print("")
        case _:
            print("Invalid Choice!!")
            
    if choice == 10:
        break
        