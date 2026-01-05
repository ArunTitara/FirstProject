while True:
  mark = int(input("Enter your exam mark: "))
  if mark >= 90 and mark < 100:
    print("Excellent")
  elif mark >= 80 and mark < 90:
    print("Very Good")
  elif mark >= 70 and mark < 80:
    print("Good")
  elif mark >= 60 and mark < 70:
    print("Better")
  elif mark >= 50 and mark < 60:
    print("Fair")
  elif mark >= 40 and mark < 50:
    print("Pass")
  elif mark < 40:
    print("Fail")

