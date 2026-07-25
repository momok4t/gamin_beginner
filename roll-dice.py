import struct 
import os 
NAME_LEN = 50 
TXT_FILE = "students.txt"
BIN_FILE = "students.bin"

RECORD_FORMAT = "<i50sif"
RECORD_SIZE = struct.calcsize(RECORD_FORMAT)

def add_student_text():
   student_id = int(input("ID: "))
   name = input("Name: ")
   age = int(input("age: "))
   gpa = float(input("GPA: "))
   
   with open(TXT_FILE, "a") as f : 
      f.write(f"{student_id}, {name}, {age}, {gpa:.2f}\n")
      #f.write("student id: ",student_id, "name: ",name, )
   print("student saved to: " + TXT_FILE)

def list_student_text(): 
   
   try: 
      with open(TXT_FILE, "r") as f : 
         print("\n------student(s ) from: " + TXT_FILE + "------")
         count = 0 
         for line in f: 
            count+= 1
            print(f"{count:2d} {line}" , end =" ")
         if count == 0: 
            print()
   except FileNotFoundError: 
      print(f"No text records yet ({TXT_FILE}) not found.\n")
def search_student_text(): 
   try: 
      
      with open(TXT_FILE, "r") as f : 
         target_id = int(input("Enter ID to research: "))
         found = False 
         for line in f : # while (fgets(word , 3556, fp ))
            parts = line.strip().split(",")
            sid , name , age , gpa = int(parts[0]), parts[1], int(parts[2]), float(parts[3])
            if sid == target_id : 
               print(f"Found -> ID:{sid} Name:{name} age:{age} GPA:{gpa:.2f}\n")
               found = True 
               break 
         if not found : 
            print(f"No text records yet.\n")
   except FileNotFoundError : 
      print("no text records yet.\n")
      
def count_character_text(): 
   try: 
      with open(TXT_FILE, "r") as f : 
         count = 0 
         while True : 
            c = f.read(1)
            if c == "" : 
               break 
            count += 1
         print(f"Total characters in {TXT_FILE} : {count}\n")
   except FileNotFoundError : 
      print('No text records yet.\n')
      
   #======================================
   # part 2 - Binary file handling (struct.pack , struct.unpack)
   #======================================
   
def add_student_binary(): 
   student_id = int(input("ID: "))
   name = input("Name: ")
   age = int(input("age: "))
   gpa = float(input("GPA: "))
   
   packed = struct.pack(RECORD_FORMAT, student_id, name.encode()[:NAME_LEN], age , gpa)
   with open(BIN_FILE, "ab") as f : 
      f.write(packed)
   print(f'student saved to{BIN_FILE} binary\n')
   
def list_students_binary(): 
      try: 
         with open(BIN_FILE, "r") as f : 
            print(f'\n--------Student (from {BIN_FILE}, binary)-------')
            count = 0 
            while True : 
               chunk = f.read(RECORD_SIZE)
               if len(chunk) < RECORD_SIZE: 
                  break 
               sid , name_bytes , age , gpa = struct.unpack(RECORD_FORMAT, chunk)
               name = name_bytes.split(b"\x00")[0].decode()
               count += 1
               print(f"{count:.2d} ID:{sid} Name:{name} Age:{age} GPA: {gpa:.2f}")
            if count == 0 :
               print("file is empty")
            print()
      except FileNotFoundError : 
         print(f"No binary records yet ({BIN_FILE} not found).\n")

def jump_to_record_binary(): 
   try: 
      with open(BIN_FILE,"rb") as f: 
         f.seek(0, os.SEEK_END)
         size_bytes = f.tell()
         total_records = size_bytes // RECORD_SIZE
         print(f"Total binary records: {total_records}")
         
         if total_records == 0:
            print()
            return 
         index = int(input(f"Jump to which record?(0 to {total_records - 1}): "))
         if index < 0 or index >= total_records : 
            print("Invalid index\n")
            return 
         
         f.seek(index * RECORD_SIZE, os.SEEK_SET)
         chunk = f.read(RECORD_SIZE)
         sid, name_bytes,age , gpa = struct.unpack(RECORD_FORMAT, chunk)
         name = name_bytes.split(b"\x00")[0].decode()
         print(f"Record #{index}--> ID:{sid} Name :{name} , Age : {age}, GPA :{gpa:.2f}")
         f.seek(0)
         print("(cursor rewound back to byte 0)\n")
   except FileNotFoundError : 
      print("No binary record yet.\n")
def update_gpa_binary():
   try: 
      with open(BIN_FILE, "rb") as f : 
         target_id = int(input("Enter ID to update GPA: "))
         
         record_pos = 0 
         found = False 
         while True : 
            chunk = f.read(RECORD_SIZE)
            if len(chunk) < RECORD_SIZE: 
               break 
            sid  , name_bytes, age , gpa = struct.unpack(RECORD_FORMAT, chunk)
            if sid == target_id : 
               found = True 
               break 
            record_pos += RECORD_SIZE
            if not found : 
               print("ID not found.\n")
               return 
            new_gpa = float(input("New GPA: "))
            f.seek(record_pos, os.SEEK_SET)
            name = name_bytes.split(b"\x00")[0].decode()
            packed = struct.pack(RECORD_FORMAT, sid , name.encode()[:NAME_LEN], age ,new_gpa)
            f.write(packed)
            
            print("--> GPA update in place.\n")
   except FileNotFoundError : 
      print("No binary records yet.\n")
      
def print_menu() : 
   print("=========STUDENT RECORDS MANAGER 5Python) ========")
   print(f" --- Text File ({TXT_FILE})---")
   print("1. Add student (text)")
   print("2. List students(text)")
   print("3.Search student by ID (text)")
   print("4.Count character in file")
   print(f"----- Binary file {BIN_FILE}")
   print("5. Add student (binary)")
   print("6. List student (binary)")
   print("7. Jump to record N (seek/tell)")
   print("8. Update GPA in place (r + b)")
   print("0.Exit")
   print("==================================================")
   
def main() : 
   while True : 
      print_menu()
      choice = input("choice: ").strip()
      print()
      
      if choice == "1": 
         add_student_text
      elif choice == "2": 
         list_student_text
      elif choice == "3": 
         search_student_text
      elif choice == "4":
         count_character_text
      elif choice == "5":
         add_student_binary
      elif choice == "6":
         list_students_binary
      elif choice == "7":
         jump_to_record_binary
      elif choice == "8": 
         update_gpa_binary
      elif choice == "0": 
         print("Bye!") 
         break 
      else : 
         print("Invalid chooice .\n")   

if __name__ == "__main__": 
   main() 
            

   
               
            
      
         
   