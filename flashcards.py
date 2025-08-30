class flashcard:
    def __init__(self,word,meaning):
        self.word=word
        self.meaning=meaning

    def __Str__(self):
        return self.word+'('+self.meaning+')'
flash=[]
print("welcome to flashcards application")
while(True):
        word=input("enter the name you want to add to the flashcard")
        meaning=input("enter the meaning of the word:")
        flash.append(flashcard(word,meaning))
        option=int(input("enter 0, if you want to add another flash card enter 1:"))
        if(option):
             break
        print("\n your flashcards")
        for i in flash:
             print(">",i)



