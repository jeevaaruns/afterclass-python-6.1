age=int(input('enter your age: '))
print('what eligibity do you want to take in place of your hands: ')
print('1.driving licence')
print('2.APPAR ID')
print('3.citizen ship')
choice=int(input('enter your choice: '))
if choice==1:
    if age>=18:
        print('you are eligible to apply your driving license')
        print('choose the vehicle : ')
        print('1.scooter')
        print('2.car')
        choice1=int(input('enter your choice: '))
        if choice1==1:
            print('you have applied for your bike driving licsence, you have to submit you authoritical files in the qualifier apps setting')
        else:
            print('you have applied for your car driving licsence, you have to submit you authoritical files in the qualifier apps setting')
    else:
        print('you have no authorithy to gain a driving liscence')
elif choice==2:
    if age>=18:
        print('you have all authorithy to apply your own APPAR ID FORM')
        print('please fill your personal details as per your guiders instructions and submit it in qualifiers setting')
    else:
        print('you have no authorithy to apply your own APPAR ID FORM')
else:
    if age>=18:
        print('you have all authorithy to gain your citizen ship')
        choice3=int(input('please enter your no. of years of citizen ship in your country: '))
        country=input('enter your country : ')
        if choice3>=10:
            print('you have successfully applied for your citizen ship in',{country})
            print('please upload your addar id in qualifier settings')
        else:
            print('you have not gained enough experience to have a citizen ship in',{country})
    else:
        print('you have no authorithy to apply your own citienship')

                
        
