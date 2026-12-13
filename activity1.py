#part 1
#getting input

Day=str(input("enter the day of the week(monday to sunday): "))
weather=str(input("enter weather(sunny,rainy or cloudy): "))
homework=str(input("have you completed oyur homework(yes or no)? "))

#part 2
#adding the conditions

#to check sunny weather and homework done
#cheacking weather cloudy or rainy
#use not to check home work not done
if weather=="sunny" and homework=="yes":
    print("go to the park to play")
elif weather=="cloudy" or weather=="rainy":
    print("take an umbrella with you")
elif not homework=="yes":
    print("do homework first")
else:
    print("something went wrong")

#part 3
#is weather sunny and homework is done and day is saturday

if weather=="sunny" and homework=="yes" and Day=="saturday":
    print("go outside and play with your friends")