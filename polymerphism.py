# Class 1
class India():
    def capital(self):
        print("New Delhi is the capital of India")
    def Language(self):
        print("Hindi is the most widely spoken language of India")
    def type(self):
        print("India is a developing country")

# Class 2
class USA():
    def capital(self):
        print("Washington, D.C. is the capital of USA")
    def Language(self):
        print("English is the most widely spoken language of USA")
    def type(self):
        print("USA is a developed country")     

# Obejct creation
obj_india = India()
obj_USA = USA()

# Common interfeace
for i in (obj_india, obj_USA):
    i.capital()
    i.Language()
    i.type()