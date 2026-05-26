guests=['john','muriel','tinashe','anna','leonard','tiara','peter']
print("Dear guests, I just found out that my new dinner table wont arrive in time for the dinner, so I can only invite 2 people.")
first_guest=guests.pop(0)
print("Dear John, I am sorry, I can't invite you to dinner anymore.")
second_guest=guests.pop(0)
print("Dear Muriel, I am sorry, I can't invite you to dinner anymore.")
third_guest=guests.pop(0)
print("Dear Tinashe, I am sorry, I can't invite you to dinner anymore.")
fourth_guest=guests.pop(0)
print("Dear Anna, I am sorry, I can't invite you to dinner anymore.")
fifth_guest=guests.pop(0)
print("Dear Leonard, I can't invite you to dinner anymore.")
print("Dear Leonard, I am sorry, I can't invite you to dinner anymore.")
print("Dear Tiara, you are still invited to dinner on Sunday.")
print("Dear Peter, you are still invited to dinner on Sunday.")
guests=['tiara','peter']
del guests[0:2]
print(guests)