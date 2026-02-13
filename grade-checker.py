try:
    score = int(input("enter test score 0-100: "))
    if score >= 90:
          print("Grade: A - malakas kay teacher!")
    elif score >= 80:
          print("Grade: B - good job!")
    elif score >= 70:
          print("Grade: C - average human being")
    elif score >= 60:
          print("Grade: D - bawi next life")
    else:
          print("Grade: F - ml pa!!!") 
except ValueError:
   print("ERROR INPUT!!! Please Input A Number (0-100)")
