#defin a function to calculate simple intrest and compound intrest 
def simple_intrest(p,t,r):
    si=(p*t*r)/100
    return si
def compound_intrest(p,t,r):
    ci=p*(1+r/100)**t-p
    return ci
p=int(input("Enter the principal Amount: "))
t=int(input("Enter the time: "))
r=int(input("Enter the rate of intrest: "))
print("Simple intrest is: ",simple_intrest(p,t,r))
print("Compound intrest is: ",compound_intrest(p,t,r))
#WAP to find fibonnacie series of a given number using functionn 
#WAP to find wheather the number is amstrong number or not using function




    