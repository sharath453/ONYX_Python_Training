import random

def calculate_rish(*factor):
    score=0
    try:
        for i in factor:
            if isinstance(i, (int, float)):
                score=score+random.randint(1,5)
            else:
                raise TypeError("Error :Enter the proper Datatype ")
            
        if(score>15):
            return "High Risk"
        elif(score>=10 and score<=15):
            return "Moderate Risk"
        else:
            return "Low Risk"
    
    except TypeError as e:
        print(f"{e}")
    
print(calculate_rish(1,2,3,4,"2.5"))



