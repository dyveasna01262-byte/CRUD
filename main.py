# array=["sok","veasan"]
# array.remove("veasan")
# print(array)

#tuples
# a=(1,2)
# b=a.index(1)
# print(b)    

#dict
# a={"name":"veasna","age":10}
# a["sex"]="male"
# print(a)

# set
# a={1,2,3}
# b={3,4,5,6}
# print(a.symmetric_difference(b))

# a=input("Enter Number A :");
# b=input("Enter Number B :");
# if a>b:
#     print("Number A is bigger than B ");
# elif b>a:
#     print("Number B is Bigger than A");
# else:
#     print("Number A = Number B")

# a=0;
# while a<3000 :
#     print("Number :",a);
#     a+=1
# b=[1,2,3,5];
# for a in b :
#     if a==2 :
#         continue
#     print(a)

# def Prin():
#     print("Hello");

# Prin();
# import math

# print(math.sqrt(4))



#open file

# 'w'=>'write'
# 'r'=>'read'
# 'a'=>'append'
# 'b'=>'binary mode ("rb",wb)'

# file_name=open(file='BIS.jpg',mode='rb')
# a=file_name.read()
# print(a)

# file_name=open(file='veasna.jpg',mode='wb')
# file_name.write(a)


#error handling

# try :
#    a=10/5 ;
# except:
#    print("a is error")
# else :
#    print("Number A :",a)
# finally:
#    print("Hello")


# class

# class Car:
#     def __init__(self,name,model,price):
#         self.name=name;
#         self.model=model;
#         self.price=price;
#     def Display(self):
#         return f"My car name is {self.name} and Model {self.model} ,I buy it is {self.price} $"


# class a(Car):
#     def __init__(self,name,model,price,color):
#         super().__init__(name,model,price)
#         self.color=color;
#     def Display(self):
#         return f"My car name is {self.name} and Model {self.model} ,I buy it is {self.price} $ and have color {self.color}"
# my_car=Car("RR","apple",1000)
# my_a=a("BMW","apple",100,"red")
# print(my_a.Display())

#project
import datetime
import json


file_name="Takes.json";

class Todo_list:
    def __init__(self):
        self.takes=[];
        self.file_name="Takes.json";
        self.load_task();

    def write_task(self,description):
        """Add Taskes"""
        take={
            'id':1+len(self.takes),
            'description': description,
            'complated' : False,
           'created_at': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.takes.append(take);
        self.save_task()
        print("==>you write success");

    def view_task(self):
        print("==> Your Taske ")
        print("="*50);
        
        if len(self.takes) > 0:
            for a in self.takes:
                if a['complated']:
                    status = "✔️"
                else:
                    status = " "

                print(f"{a['id']} , [{status}] {a['description']}")

        else:
             print("==> Not have data")
        print("="*50 +"\n");
    def edit_task(self):
        self.view_task()
        a=int(input("Enter your Id task for edit :"));
        for task in self.takes:
            if task['id']==a:
                print("1, edit description taske ")
                print("2, edit complated taske ")
                b=input("Enter your Taske for edit :")
                if b=="1" :
                    task['description']=input("Enter New description :");
                    self.save_task()
                    print("==>You update success");
                elif b=="2":
                    task['complated']=bool(input("Enter New complated (True / False) :"))
                    self.save_task()
                    print("==>You update success");
                else :
                    print("==>Try agin ")
            else :
                print(f"==>The id {a} not have in your Task")
    def delete_taske(self):
        self.view_task()
        a=int(input("Enter Id taske for delete :"))
        for task in self.takes:
            if task['id']==a:
                self.takes.remove(task)
                
                print("==> Delete success")
            else:
                print(f"==>The id {a} not have in your Task")

    def save_task(self):
        with open(file=self.file_name,mode='w') as myfile :
            json.dump(self.takes,myfile,indent=2)
    
    def load_task(self):
        try:
            with open(file=self.file_name,mode='r') as myfile :
                self.takes=json.load(myfile)
        except FileNotFoundError:
            self.takes=[]
        return self.takes;
    def main(self):
        while True :
            print("="*50);
            print("===welcom Task application===")
            print("1 , Read your Task ")
            print("2 , Write your Task ")
            print("3 , Edit your Task ")
            print("4 , Delete your Task ")
            print("5 , Exit your Task ")
            print("="*50+"\n");
            a=input("Enter your option (1-5):");
            if a=="1":
                self.view_task()
            elif a=="2":
                a=input("Enter your description :")
                self.write_task(a)
            elif a=="3":
                self.edit_task()
            elif a=="4":
                self.delete_taske()
            elif a=="5":
                break
            else :
                print("try agin")
         
         
if __name__=="__main__":
    a=Todo_list();
    a.main()







