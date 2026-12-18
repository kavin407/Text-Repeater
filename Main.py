#Text Repeater
print("Text Repeater")
text=input("Enter the Text: ")
count=int(input("Enter how many times want to repeat:"))
class logic:
    def function(self,text,count):
        for i in range(count):
            print(text)
a1=logic()
a1.function(text,count)