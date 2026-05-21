#create class
class IOSSTRING:
    #constructor deafault input
    def __init__(self):
        self.str1 = " "
# user input
    def GetString(self):
      self.str1 = input("Enter String : ")
    # function to get from upper string
    def printString(self):
        print("result : ", self.str1.upper())
# object creation
str1 = IOSSTRING()
# call function
str1.GetString()
str1.printString()