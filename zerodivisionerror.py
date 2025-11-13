num1= int(input("enter your number"))
num2= int(input("enter your name"))
operator= input("choose your operator ""(+,-,*,/):")
                
Results= 0
try: # try the blocks from the code below
                
    if operator=="/": # if operator is divide,you should'nt devide by 
      results =num1 / num2 
    elif operator == "*": # if operator is multiply,multiply numbers
     results =num1 * num2
    elif operator =="-":# if operator is substraction,subtract numbers
     results =num1 - num2
    elif operator =="+": # if operator is addition,add number
     results =num1 + num2
except ZeroDivisionError: #exception and error handling
  print("please enter a valid number")

print(results)








 # research on type of errors/exceptions is python