cw=40

ADULT_AGE=18
PHONE_LENGTH=11
CARD_WIDTH=40

raw_name=input("Enter Your Name:")



first_name = raw_name.strip().split()[0].lower()


title_name=raw_name.strip().title()



raw_number=input("Enter your phone number:")

number=raw_number.strip()

number_length=len(number)

valid_number=number_length==11 and number.startswith("01") and number.isdigit()



hide_number=number[0:3]+"*"*4+number[7:]


username = first_name + "_" + number[-3:]




raw_email=input("Enter Your Email:")

email=raw_email.strip().lower()

at=email.find("@")

hide_email=email[0:3]+"*"*3+email[at:]


valid_email="@" in email and email.count("@")==1 and email.endswith(".com") and " " not in email  and not email.startswith("@")




#তারিখ ইনপুট 

birthdate=input("Type Your Birth Date(dd/mm/yyyy):")

todate=input("Type today's Date(dd/mm/yyyy):")



#তারিখ ফরমেট চেক করা 

bparts=birthdate.split("/")

#জন্মদিন ভাঙার কাজ #int করতে হবে 
bday=int(bparts[0])
bmonth=int(bparts[1])
byear=int(bparts[2])

#  তারিখ ফরমেট ঠিক আছে কিনা যাচাই।

bdate=len(bparts)==3 and bparts[0].isdigit() and bparts[1].isdigit() and bparts[2].isdigit()




#আজকের দিন ভাঙতে হবে #int করতে হবে 
#p=present
pparts=todate.split("/")

pday=int(pparts[0])
pmonth=int(pparts[1])
pyear=int(pparts[2])

#  তারিখ ফরমেট ঠিক আছে কিনা যাচাই।

pdate=len(pparts)==3 and pparts[0].isdigit() and pparts[1].isdigit() and pparts[2].isdigit()


 #বয়স
age=pyear-byear
age_month=pmonth-bmonth

 #যদি এখনো জন্মদিন না আসে তাহলে বয়স থেকে     ১ বিয়োগ হবে 
 
if (pmonth,pday) < (bmonth,bday):
      age=age-1
      
      
 
      
 
      



user_id="ID"+"-"+str(byear)+"-"+number[7:]





print ("="*40)



print ("="*cw)
print (" SMART ID  CARD  ")
print ("="*cw)


print ("Holder Name:",title_name)
print ("User Name:",username)
print ("Phone Number:",hide_number)
print ("Email:",hide_email)


print ("Birth Date:",birthdate)
print ("Today:",todate)
print (f"Age:{age} Year ")


print ("\n ")
print ("="*cw)

print ("Number is Valid:",valid_number)

print ("Email is valid:",valid_email)
print ("Adult:",age>=18)

print ("Date format is valid?:",bdate and pdate)


print ("="*cw)
print ("="*cw)

print ("User Id:",user_id)