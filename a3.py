weather = (1,0,0,0,1,1,0)
rainy = 0
sunny = 0
for i in weather:
    if (weather[i]==0):
        rainy+=1
        print(weather[i])
    else:
        sunny+=1
        print(weather[i])
if (rainy>sunny):
    print("it is rainy today")
else:
    print("it is sunny today")