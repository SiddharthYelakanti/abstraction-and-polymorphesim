from abc import ABC, abstractmethod

# Create class
class sample(ABC):
    # Function to print a value
   def display(self , x):
      print("Passed value " , x)

   @abstractmethod
   def task(self):
    pass

class sample_child(sample):
  def task(self):
    print("I am inside the task function")

  def show(self):
    print("I am inside the child class") 

obj = sample_child()
obj.task()
obj.display(5)
obj.show()       

