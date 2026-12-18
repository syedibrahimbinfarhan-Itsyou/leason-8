#entry checker

print("======pool entery checker======")

#part 1
#ask questions

age=int(input("how old are you? "))
can_swim=input("can you swim 25 meters(yes/no)? ")
adult_here=input("is an adult with you(yes/no)? ").strip().lower()

#part 2
#decision heading

print()
print("====entery deision====")
print("-" * 32)

#part 3
#which age group

if age<4:
    print("age group:toddler")
elif age<12:
    print("age group:child")
elif age<18:
    print("age group:teen")
else:
    print("age group:adult")

#part 4
# can you swim in deep pool

if can_swim=="yes" and adult_here=="yes":
   print("deep pool: allowed - because you can swim and a adult is with you.")

#part 5
#shallow end
if age<12 or can_swim=="no":
    print("shallow end:stay in the shallow end today")

if not (adult_here=="yes"):
    print("reminder:no adult tell a lifegaurd")

#challenge
#if can swim is answered incorectly

if can_swim!="yes" and can_swim!="no":
    print("input error:please answer the swimming question with yes or no")