red=int(input("enter the electricity reading:"))
bill1=0
bill2=0
bill3=0
bill4=0
if(red<=100):
    bill1=red*0
    print("the cost of electricity:",bill1)
elif(red<=200):
    bill2=(100*0)+((red-100)*3.5)
    print("the cost of electricity:",bill2)
elif(red<=300):
    bill3=(100*0)+(100*3.5)+((red-200)*5)
    print("the cost of electricity:",bill3)
else:
    bill4=(100*0)+(100*3.5)+(100*5)+((red-300)*7.5)
    print("the cost of electricity:",bill4)  
print("the readings in the bill1 is * by 0")
print("the readings in the bill2 is * by 3.5 and the first(0-100)reading are subtracted")
print("the readings in the bill3 is * by 5 and the first(0-100)second(100-200)are subtracted")
print("the readings in the bill4 is * by 7.5 and the first(0-100)second(100-200)third(200-300)are subtracted")
