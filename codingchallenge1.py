# coding challenge 1                                                                                  
maths = 59
physics = 84
chemistry = 70
biolagy = 65
english = 92                           
t = maths + physics + chemistry + biolagy + english 
p = (t / 500) * 100
print ('Total Marks =' ,t, '/ 500')
print ('Percentage =' ,p, '%')
if p <= 49 :
    print ('Grade = F')

elif p >= 50 and p < 60 : 
    print ('Grade = D')

elif p >= 60 and p < 70 : 
    print ('Grade = C')

elif p >= 70 and p < 80 : 
    print ('Grade = B')

elif p >= 80 and p < 90 : 
    print ('Grade = A')

else :
    print ('Grade = A+')
