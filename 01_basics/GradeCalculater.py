marks = float(input("Enter your marks: "))

match marks:
    case marks if marks < 0 or marks > 100:
        print("Invalid Marks")     
    case marks if marks < 60:
        print("Fail")
    case marks if 60 <= marks < 70:
        print("Grade D")
    case marks if 70 <= marks < 80:
        print("Grade C")
    case marks if 80 <= marks < 90:
        print("Grade B")
    case marks if 90 <= marks <= 100:
        print("Grade A") 