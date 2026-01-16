team_list = []
individual_list = []
individual = []
scored1 = []
points= []
point_rank = []
person_scores = []
sp = lambda: print ("\n")
line = lambda: print ("===============================================================")
un_line = lambda: print ("----------------------------------------------------------------")
un_line()
print ("this is a scoring system for competitions") 
un_line()
sp()
competition = int (input ("what competition (1 = teams / 2 = individual): "))#if it is a team or if it is indivdual people
if competition == 1 :
    sp()
    range_number = int (input ("how many teams are there: "))
    def team_name ():
        b = 1
        for i in range (range_number) :

            team = input ("Enter the name of team" + str(b) + ": ")
            team_list.append (team)
            b += 1
        return team_list
    team_name()
    print ("the teams are : ",team_list)
    sp()
    line()
    event = input ("what event? (esports, sports, maths, writing coding ): ")
    sp()
    line() 
        #asking who scored and how many points they got
    global point1, point2, point3, point0
    for i in range (range_number):
        team_scored = str (input("score for: "))
        
        if team_scored == team_list[0]:
            point_worth = int(input("what was the score (1-10)"))
            point0 = point_worth
            line()
        elif team_scored == team_list[1]:
            point_worth = int(input("what was the score (1-10)"))
            point1 = point_worth
            line()
        elif team_scored == team_list[2]:
            point_worth = int(input("what was the score (1-10)"))
            point2 = point_worth
            line()
        elif team_scored == team_list[3]:
            point_worth = int(input("what was the score (1-10)"))
            point3 = point_worth
    
    line()
    
    global point_rank0, point_rank1, point_rank2, point_rank3
    scores = [
        (team_list[0], point0),
        (team_list[1], point1),
        (team_list[2], point2),
        (team_list[3], point3)
    ]
    rank3 = "rank3"
    rank2 = "rank2"
    rank1 = "rank1"

    if point0 >5:
        point_rank0 = rank3
    elif point0 ==5:
        point_rank0 = rank2
    elif point0 <5:
        point_rank0 = rank1

    if point1 >5:
        point_rank1 = rank3
    elif point1 ==5:
        point_rank1 = rank2
    elif point1 <5:
        point_rank1 = rank1

    if point2 >5:
        point_rank2 = rank3
    elif point2 ==5:
            point_rank2 = rank2
    elif point2 <5:
        point_rank2 = rank1

    if point3 >5:
        point_rank3 = rank3
    elif point3 ==5:
        point_rank3 = rank2
    elif point3 <5:
        point_rank3 = rank1
   
    # score board so that people can view thier scores
    print ("your scores for",event,"is")
    sp()
    line()
    print ("the score for",team_list[0]," is:", point0 ,"and the rank is",point_rank0,"")
    line()
    print ("the score for",team_list[1]," is:", point1,"and the rank is", point_rank1, "")
    line()
    print ("the score for",team_list[2]," is:", point2,"and the rank is", point_rank2, "")
    line()
    print ("the score for",team_list[3]," is:", point3 ,"and the rank is", point_rank3, "")
    line()
 
elif competition == 2: #This is for individual 
    range_people = int (input("how many people are compeating: ")) #to make a base of how many people are compeating
    line()

    def person_name ():
        b=1
        for i in range (range_people):
            individual = input ("enter name of people competing "+str(b)+": ") #to make a list of the people that are compeating
            individual_list.append (individual)
            b+=1
        return individual_list
        
    person_name()

    line()
 
    print ("these are the participants  names: ",individual_list) #to list who they are
 
    line()
 
    event = input ("what event? (esports, sports, maths, writing coding ): ") #ask the event they are partisipating in
 
    line()
 
    for i in range (range_people): #loop to get who scored and what was their scores for each individual
        individual_scored = input("who scored: ")

        if individual_scored in individual_list:
            index = individual_list.index (individual_scored)
            point_worth = int (input("what was there score (1 - 10): "))
            line()
            points.append(point_worth)

            if point_worth >5:
                point_rank1 = "rank3"
            elif point_worth ==5:
                point_rank1 = "rank2"
            elif point_worth <5:
                point_rank1 = "rank1"
            else:
                point_rank1 = "unranked"
            point_rank.append(point_rank1)
       
    print ("your scores for",event,"are:")
    for i in range (range_people): #score board so that people can view thier scores
        print(f"the score for: {individual_list[i]} :is: {points[i]}: the rank is:",point_rank[i])
        line()
