print("Welcome to the rabit🐇 game")
field = [['🍀', '🍀', '🍀'],['🍀', '🍀', '🍀'],['🍀','🍀','🍀']]
print("where should the tabit🐇 go? \n")
print(f"{field[0]} \n{field[1]} \n{field[2]}")
rabit_place = input("Please choose a row and a column: \n")
if not rabit_place in ['11','12', '13', '21', '22', '23', '31', '32', '33']:
    print("Ivnalid answer, please try again")
    exit()
row = int(rabit_place[0])
column = int(rabit_place[1])
field [row-1] [column-1] = '🐇'
print(f"Success \n{field[0]} \n{field[1]} \n{field[2]}")
