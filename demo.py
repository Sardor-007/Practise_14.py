#capitals={"usa":"washington d.c"
       #   "india""new delhi",
       #  "chine":"beijing"
         # "russsia""moscow" }
#print(dir(capitals))
#print(help(capitals))
#print(capitals.get("japan"))
#if capitals.get("russia"):
    #print("that country exists")
#if capitals.get("japan"):
   # print("that capitL exists")
    #print(capitals)

#1 get structure

#student={
  #  "name":"ali",
    #"age": 15
#}
#print (student.get("name"))
#print(student.get("age"))


2.
#scores = {
  #  "Ali": 85,
   # "Vali": 90,
    #"Hasan": 78
#}
#name=input("please enter your student name:")
#score=scores.get(name)
#if score is None:
  #  print("not found")
#else :
# print("score",score)

3

#products = {
  #  "apple": 3,
   # "banana": 2,
    #"orange": 4
#}
#product_name=input("pleae enter your product name")
#product=int(input("enter quantity"))
#price = products.get(products)
#if price is None:
   # print("product not available")
#else:
   # total = price * quantity
   # print("total cost", total)

  # 4 problem

#products = {
    #"apple": 3,
   # "banana": 2,
   # "orange": 4
#}
#product_name=input("please enter your product name")
#quantity=int(input("enter quantity"))
#price= products.get("product_name")
#if price is None:
  #  print("product not available")
#else:
   # total = price * quantity
#print(f"total cost",total)

#5 problem
#course_catalog = {
   # "CS101": "Intro to Programming",
   # "MATH201": "Linear Algebra",
    #"ENG105": "Academic Writing"
#}
#search_code = "BI101"
#result = course_catalog.get(search_code,"course not found")
#print(f"result:{result}")

#keylar bilan ishlgan vaqti 
#keys = list(student.keys())
#print(keys[0])



 #add qoshish usili and update

#students = {
    #"Ali": 85,
    #"Vali": 90,
    #"Hasan": 78
#}
#name=input("please enter your student name")
#score =int(input(" enter score"))
#if name in students:
  #  students[name] = score   # update
#else:
  #  students[name] = score   # add

#print("updated dtudents:")
#print(students)

#problem
#employees = {
  #  "Ali": 5000,
   # "Vali": 6000,
    #"Hasan": 5500
#}
#employes_name=input("please enter your employes name")
#salary=int(input("enter your salary"))
#if name in employees
 #employees[name] = salary

#else:
 #employees[name] = salary
 #print("updated employees")
# print("employes")





#TUTORIAL PROBLEM
#products = {
   # "101": ("Milk", 2.50),
    #"102": ("Eggs", 3.00),
    #"103": ("Bread", 1.75),
   # "104": ("Cheese", 4.50),
   # "105": ("Apple", 0.50)
#}

#cart = ["101", "105", "105", "999", "103", "105"]
#my_dict=[]
#product_name=input("enter your product name")
#price=products.get("price")
#for item in cart:
   # print("item")
#if products in products:
   # print("price",products[products])

#else:
    #print("item id not found")
    #grand_total = 0
    #for item, quantity in cart.items():
    # price = products.get(item, 0)  # agar product database’da yo‘q bo‘lsa 0
    ##total = price * quantity
    #grand_total += total
    #print("Grand Total:", grand_total)


    