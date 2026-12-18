#1

class Movie:
    def __init__(title,directer,releaseyear,self):
         self.title = title
         self.directer = directer
         self.release_year = release_year
    def display(self):
         print("title_name",self.title)
         print("directer_name",self.directer)
         print("relese_date",self.release_year)
Movie1.Movie =("task8","zabi","2027")
Movie2.Movie = ("task","shaikh","2028") 
 

#2 

class Laptop:
    def __init__(brand,ram,storage,self):
        self.brand = brand
        self.ram = ram
        self.storage = storage

    def display(self):
            print("brand name ",self.brand)
            print("ram  name ",self.ram)
            print("storage ",self.storage)
              
sales1 = Laptop("hp","8","256", )                   
sales1.display("hp","8","256",)

#3

class Menuitem:
     def __init__(item_name , price, self):
          self.item_name = item 
          self.price = price
        def display(self):
        print(f"Item: {self.item_name} | Price: ₹{self.price:.2f}"

Menu_items = [
        MenuItem("Burger", "120.50"),
        MenuItem("Pizza", "250.00"),
        MenuItem("Pasta", "180.75")]
menu_items.display("burger","120.50",self)
     
#4 

class Book_item :
            def __init__(self,title,quantity):
            self.title = title
            self.quantity = quantity

            def display_stock(self):
            print("book title",self.title)
            print("available stock",self.quantity)
book1 =Book_item("python programming",50)
book1.display_stock(self)

#5

class Electricitybill():
        def __init__(self,customer_name,units)
        self.customer_name = customer_name
        self.units = units

        def calculate(self):
        print("zabi:",self.customer_name)
        print("total_bill:",self.units)

total1 = ElectricityBill["zabi","500"]

total1.calculate(self)

#6

class Ticket:
    def __init__(self, passenger_name, destination, fare):
        self.passenger_name = passenger_name
        self.destination = destination
        self.fare = fare

    def display_ticket(self):
        print("Passenger Name:", self.passenger_name)
        print("Destination:", self.destination)
        print("Fare:", self.fare)


t1 = Ticket("Zabi", "Hyderabad", "1500")
t1.display_ticket()

#7

class ExamResult:
    def __init__(self, student_name, m1, m2, m3):
        self.student_name = student_name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def total_marks(self):
        return self.m1 + self.m2 + self.m3

    def average_marks(self):
        return self.total_marks() / 3


s1 = ExamResult("Zabi", "80", "75", "90")

print("Student:", s1.student_name)
print("Total Marks:", s1.total_marks())
print("Average Marks:", s1.average_marks())


#8

class CartItem:
    def _init_(self, product_name, unit_price, quantity):
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity

    def total_cost(self):
        return self.unit_price * self.quantity


item = CartItem("Laptop", "25000"," 2")

print("Product:", item.product_name)
print("Total Cost:", item.total_cost())


#9

class Digital_wallet:
        def __init__(self,balance)
        self.balance = balance

        def add money(self):
        if amount >0:
              print("money added")
        else amount <0:
                print("cancelled")


        def spend money(self):

#10

class Attedance:
        def__init__(self)
        self.__count = 0

        def mark_attendance(self):
        self.__count +=1
        print("attendance marked")

        def display_attendance(self):
        
        print(" attended classes:",self.__count)


a = Attendance()

a.mark_attendance()
a.mark_attendance()


#11
 
class EmployeeLeave:
    def __init__(self, balance):
        self.__balance = balance

    def request_leave(self, days):
        if days <= 0:
            print("Invalid Leave Request")
        elif days <= self.__balance:
            self.__balance -= days
            print("Leave Approved")
        else:
            print("Insufficient Leave Balance")

    def display(self):
        print("Remaining Leaves:", self.__balance)


e1 = EmployeeLeave("20")
e1.request_leave("5")
e1.display()


#12 
 

class Applinece:
	def __init__(self,brand,power)
	self.brand = brand
	self.power = power 


class Washingmachine(Applinece):
	def __init__(self,brand,power,capacity):
	 super.__init = (brand,power)
	  self.capacity = capacity
	
	def display(self):
	print("brand is ",self.brand)
	print("power is",self.power)
	print("capacity is ",self.capacity)


class Microwave(applinece):
	def __init__(self,brand, power,type)
		super.__init__ = brand,power 
		self.type = type 

	def display_details(self)
		print("brand",self.brand)
		print("power",self.power)
		print("type",self.type)
	


b = Washingmachine("suamsung","500w","15kg")
c = Micriwave("LG","600w","14kg")

b.display()
c.display_details()


#13 

class Library_member:
	def __init__(self,member_name,member_id)
		self.member_name = member_name
		self.member_name = member_name

 
class Regular_member(library_member):
	def __init__(self,member_name,member_id)
		super.__init__ = member_name,member_id
		self.limit. = 3	

	def display(self):
		print("name",self.member_name)
		print("id",self.member_id)


class Premium_member(Library_member):
	def __init__(self,member_name,member_id):
	super.__init__ = member_name,member_id
	self.limit = 10

	def display_val(self):
	print("name",self.member_name)
	print("id",self.member_id)


a = Regular_member("zabi","2712")
b = Premium_member("danial","2525")

a.display()
b.display_val()

#14 

class Course :
        def __init__(self,course_name,duration):
            self.course_name = course_name 
            self.duratin = duration

class Online_course(course):
        def __init__(self,coure_name,duration,platform):
        super().__init__ = course_name,duration
        self.platform = platform

        def display(self):
        print("course name",self.course_name)
        print("duration",self.duration)
        print("platform",self.platform)

class Class_roomcourse(course):
        def __init__(self,course_name,duration,location):
        super().__init__(course_name,duration)
        self.location = location

        def display(self):
        print("course",self.course_name)
        print("duration",self.duration)
        print("location",self.location)

o = online_course("python","3 months","google meet")
c = class_roomcourse("data science","6 months","hyderabad")

o.display()
print()
c.display()


#15


class Email_notification:
        def send(self):
            print("sending email notification")

class Sms_notification:
        def send(self):
            print("sending sms notification")


class App_notification: 
        def send(self):
            print("sending app notification")



notification = [
     Email_notification(),
     Sms_notification(),
     App_notification()
]

for n in notifications:
    n.send()
