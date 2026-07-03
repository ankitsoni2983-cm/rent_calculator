## INPUT WE NEED FROM USERS
#1st= total rent of the flate
#2nd= total food expense
#3rd= total electricity unit
#4th= charge per unit of electricity
#5th= total amount expend on goods 

## OUTPUT
#total amount you've to pay is :

rent= int(input('enter the rent of the flat= '))
food= int(input('enter the total food expense= '))
electricity_unit= int(input('enter the total electricity unit= '))
charge_per_unit= int(input('enter the charge per unit of electricity= '))
goods= int(input('enter the total amount expend on goods= '))
members= int(input('enter the total number of members= '))

electric_bill= electricity_unit * charge_per_unit
total_amount= (rent + food + electric_bill + goods) // members

print('total amount you have to pay is:', total_amount)