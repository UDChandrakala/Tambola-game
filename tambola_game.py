import random
def tambola_menu():
    print("welcome to tambola game and what is your name")
    l=[]
    user=input()
    print('how many players are playing')
    players_num=int(input("enter number of players"))
    found=True
    if players_num<2 or players_num>10:
        print("enter valid number of players say from 2 to 10")
        found=False
    else:
        if found:
            print("enter names of players")
            players_name=list(input().split())

    assign={}
    for person in players_name:
        assign[person]=[random.randint(1,100) for i in range(10)]
    print(assign)

    res=players_num*10
    for i in range(1,res):
        num=random.randint(1,100)
        l.append(num)
        
    print("final list")
    print(l)

    match_count={}
    for person in assign:
        count=0
        for ele in assign[person]:
                if ele in l:
                    count+=1
        match_count[person]=count
    for person,count in match_count.items():
        print(person,"->",count)
    winner = ""
    highest=0
    for person,count in match_count.items():
        if count>highest:
            highest=count
            winner=person
    print("winner is",winner)
    print("total matches",highest)
tambola_menu()