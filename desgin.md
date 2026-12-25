Project  name :- Splitease 
Problem in 5 line:-
so basically this webapp handle  expense settlement , track them , save them,  share them, whenever any group go to trip and someone  who spend their money during trip
then later people forget to repay them back ,and make lot's confusion about to settle , so here is my webapp that can help people , to track  expense during trips, and also  settledown when trip done 

Question I ask to real user:-
1. Is this webapp  release people actually help them ?
2. which things i sholud improve to ?
3. give me 2 reason to not use this webapp


Things That should not do by SplitEase :- SplitEase on user 
SplitEase need internet to save there data in server
app more about touchscreens rather then typing 


WorkFlow :-  Firstly user login /sign up -> then he can make Group , check history ,so when choose make Group , name of trip or group , then add friends name e.g Nikhil , Darshil , Deeti ,create group , then after  add expense ,name of expanse , who paid or paid by many people , so we make there a option e.g 10000 nikhil and deeti paid  by 5000 ,5000 or there we saw each persion split , after adding mutiple expense , there option settle down  then automatically saved in  histor , and we also give option to pdf or somthing that can share with friend every settlement !


Now How our algorithm works 

So When User select Settle Down , we go through one by one settlement e.g
expense  Paid by     Split           each
3000     Nikhil      3              1000
900      Darshil     3              300
600      Deeti      Deeti and Darshil 300


first take down nikhil 3000 - cut him self first 1000 so  2000 , then check how owes check 2nd expense there is 300 , so now cut down 1700 then 3rd there no owes 
then  darshil  900 - cut himself 300 so now check 1st expense of 1000 whos nikhil then check how much nikhil owes 300 cut 700 owes then  check  next who paid by himself skip , then we go 3rd deeti 300 owes but check deeti there is deeti owes darhil so here get equally
then deeti 600 cut herself 300 , so 300 but not included nikhil so  , first expense 1000 , then second 300 but already settle down 

so final 

nikhil get 1700
darshil owes 700
deeti owes  1000


Note i know above algorithm have gaps , not fully prepared , mistake , even became slow 

question i have  according your project proposal like , here how to custome , and how we do when 2 person pay , and when authorise ,and authentication , so how can people see there settlement in other , like i can see only that settlement that open in there account , like darshil , nikhil , deeti go on trip , if settle ment done in nikhil mobile, and 2nd grp nikhil , kevin, ansh  grp 2nd settlement done in ansh , then how can check  in ansh phone's settlement in nikhil's account ????


