
image="""                                ___,,,.::::---::::.,,,___
                      _,,:~'''```                       ```'''~:,,_
                   /'`  ':                                      '  `'\
                   |     |                                     :`    |
                   |     |                                     |    .'
                   ',    |                                     |    |
                    |    |            ,,,_                     |    |
                    |    :._,,,/''``',    |~,___              .`   .'
                   ._____:|    _:     ````     ___'~,         |    :
              _,\))'~~,    ````` .___        :``  `\ ',       |    |
            ,'` ',,_,,'./||,   -|`  `':       `''''`  `|```````_|)(|
          ,'           '|||(`   `''''`                 ', _,:||:|::|
         :(~~~~/~~~/~~~~~))~~~~~~~~~~~~~~~~~~\~~~~/~~~~\)|:|::::|::|
         |     |:::|         ,,,,,,,.        |::::|    |:::|::::|::|
         |,,,,,|:::|,,,,,,,,,| ___  \,,,,,,,,|::::|,,,,|:::|::::|::|
         :     |:::|         | )@#  :        |::::|    |:::|::::|::|
         :     |:::|         | :@|  :        |::::|    |:::|::::|::|
         :     |:::|         |______:        |::::|    |:::|::::|::|
         :     |:::|                         |::::|    |:::|::::|::|
         :     |:::|                         |::::|    |:::|::::|::|
         :     |:::|                         |::::|    |:::|::::|::|
         |...._|,,,|.........................|,,,,|....|:::|::::|:*`
         |`````````````````````````````````````````````|:::|_:*'`
         |                                             |_:*'`
         ````````````````````````````````````````````````         ,:~~~,
  ,''``'~,                                                 /'```'\',,,,~`
  `'~~~~'                                              /''''\~-~~`
                                                       `'~~'`

                               ascii.co.uk

"""
print("Welcome to the Treasure island ")
choice1=input("Your at a cross road ,where do you want to go ? left or right \n").lower()

if choice1=="left":
    print("you're at a cross road.where do you want to go ")
    choice2=input("Type 'wait' to wait for boat.Type 'swip' to swim across:").lower()
    if choice2=='wait':
        print("You arrive at the island unharmed.There is a house with 3 doors.")
        choice3=input("One red,One yellow and one blue. Which colour do you choose?").lower()
        if choice3=='yellow':
            print("Congratulations you win the game")
        elif choice3=='red':
            print("You're burned by fire,GAME OVER")
        elif choice3=='blue':
            print("Eaten by beasts ,GAMEOVER")
        else:
            print("sorry,GAME OVER")
    else:
        print("You are attacked by trout ,GAME OVER")
else:
    print("you fell in the hole,GAME OVER")

