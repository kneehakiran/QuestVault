#QUESTVAULT 
def view_quests():
   for index, quest in enumerate(quests):
    print(index + 1, quest)

def save_xp():
   file = open('xp.txt','w')
   file.write(str(xp))
   file.close()

def save_quests():
   file = open('quests.txt','w')
   for quest in quests:
      file.write(quest+'\n')
   file.close()

file = open('quests.txt','r')
quests = file.read().splitlines()
file.close()
file = open('xp.txt','r')
saved_xp = file.read()
file.close()
xp = int(saved_xp)
level = 1
while True:
    print('\nQUESTVAULT')
    print('1. Add Quest')
    print('2. View Quests')
    print('3. Exit')
    print('4.Complete Quest')
    print('5.Stats')
    choice = input('Choose option:')
    if choice == '1':
      quest = input('Enter your quest:')
      quests.append(quest)
      save_quests()
      xp += 10
      save_xp()
      if xp >= 50 and level == 1:
         level = 2
         print('LEVEL UP!')
      print('XP:',xp)
    elif choice == '2':
      view_quests()
    elif choice == '3':
        print('Goodbye Adventurer!!')
        break
    elif choice == '4':
       view_quests()
       quest_num = int(input('Enter quest number to complete: '))
       quests.pop(quest_num - 1)
       save_quests()
       print('Quest Completed!')
    elif choice == '5':
       print('XP:', xp)
       print('Level:', level)
       print('Total Quests:', len(quests))
    else:
       print('Invalid input')
    
