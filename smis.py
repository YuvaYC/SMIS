sdt = {}
phy = None
chem = None
maths = None
eng = None

def add_sdt():
	n = int(input("Enter the number of students to be added: "))
	for i in range(n):
		name = input("Enter student's name: ")
		adrs = input("Enter student's address: ")
		city = input("Enter student's city: ")
		pc = int(input("Enter student's pincode: "))
		con = int(input("Enter student's Parent's/Guardian's Contact Number: "))
		yr = int(input("Enter student's year(1/2): "))
		comb = input("Enter student's combination: ")
		batch = input("Enter student's batch: ")
		rno = int(input("Enter student's Unique Roll Number: "))
		sdt.update({rno: [name]})
		print(f"""
		\t MAHESH PU COLLEGE
		Student Name: {name} \t Roll No.: {rno}
		Stream: {"Science" if comb == ("PCMC" or "PCMB") else "Commerce"} \t Combiination: {comb}
		Class: {yr} \t \t Batch: {batch}
		Address: {adrs}
		City: {city} \t \t Pin Code: {pc}
		Parent's/Guardian's Contact No.: {con}""")

def add_marks():
	while True: 
		rno = int(input("Enter student's Roll Number: "))
		phy = int(input("Physics: "))
		chem = int(input("Chemistry: "))
		maths = int(input("Mathematics: "))
		eng = int(input("English: "))
		total = phy+chem+maths+eng
		pcent = float(total/3)
		grade = "A" if pcent >= 85 else "B" if pcent >= 75 and pcent < 85 else "C" if pcent >= 50 and pcent < 75 else "D" if pcent >= 30 and pcent < 50 else "F"
		sdt[rno].append(pcent)
		print(f"""
		Student: {rno}
		Phsyics: {phy}/70
		Chemistry: {chem}/70
		Mathematics: {maths}/80
		English: {eng}/70
		Total = {total}/300 --- {pcent}%
		Grade = {grade}
		""")

def attendance():
	while True:
		pre = input("Enter the number of days present: ")
		
		if pre.lower() == "exit":
			break
		elif pre == '':
			continue
		working_days = int(pre)/24
		if working_days >= 0.78:
			print("The student is a defaulter")
		else:
			print("The student is short of attendance")
			
def see_all():
	for value in sdt.values():
		print("="*50)
		print(f"Student Name: {value[0]}\nPercentage: {value[1]}\n")
		print("="*50)

print("		Mahesh PU College - Student Management System")
print('''
type \"help\" for more information\"
''')


while True:
	menu = input(">")
	ml = menu.split()
	try: 
		if ml[0] == "add" and ml[1] == "sdt":
			add_sdt()
			
		elif ml[0] == "add" and ml[1] == "marks":
			add_marks()
		
		elif menu.lower() == "attendance":
			attendance()
		
		elif menu == "help":
			print("""
		add <marks>\t\t\t add marks of a student
		add <sdt>\t\t\t add new student
		help\t\t\t shows all commands
		attendace\t\t\t check attendance of student
		""")
		
		elif ml[0] == "see" and ml[1] == "all": 
			see_all()

		elif ml[0] == "see" and ml[1] == "topper":
			sdtl = list(sdt.values())
			top = []
			for pm in sdtl:
				top.append(pm[1])
			print(max(top))
			
		elif ml[0] == "see" and int(ml[1]) in sdt.keys():
			print(f"Student Name: {sdt[int(ml[1])][0]}\nPercentage: {sdt[int(ml[1])][1]}")
	except Exception as e:
		print(e)
		continue
	else:
		continue

