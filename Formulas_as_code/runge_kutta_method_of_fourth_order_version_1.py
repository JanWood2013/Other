print()#only deign
print()#only design
print("RUNGE KUTTA METHOD OF FOURTH ORDER")
print("This program is used to solve first order ordinary differential equations using the Runge Kutta method of fourth order.")
print("---------------------------------------------------------------------------------------")
print("This programm was created by JanWood2013")
print("")#only design
print("")#only design

input("Please only enter differential equations of the form dy/dx = f(x,y) where f(x,y) is a function of x and y. Press enter to continue.")#makes sure the user knwos what kind of differential equations can be solved
print()#only design

x_0 = float(input("Enter the value of x_0: "))#asks for every necessary value for the calculation
y_0 = float(input("Enter the value of y_0: "))
h = float(input("Enter the value of h: "))


def f(x,y):
    r = x + y 
    return r

k_1 = f(x_0,y_0)#calculates the value for the first "piece" of the Runge Kutta method
print("k_1 = ", k_1)

k_2 = f(x_0 + (h/2), y_0 + (k_1 * (h/2)))#calculates the value for the second "piece" of the Runge Kutta method
print("k_2 = ", k_2)

k_3 = f(x_0 + (h/2), y_0 + ((h/2)*k_2))#calculates the value for the third "piece" of the Runge Kutta method
print("k_3 = ", k_3)

k_4 = f(x_0 + h, y_0 + (h * k_3))#calculates the value for the fourth "piece" of the Runge Kutta method
print("k_4 = ", k_4)
print()#only design

x = x_0 + h#calculates the x value as a part of the result 
y = y_0 + h/6 * (k_1 + (2*k_2) + (2*k_3) + k_4)#calculates the y value as a part of the result

print("Results:-------------------------")
print("x = ", x)
print("y = ", y)
print()#only design
print()#only design