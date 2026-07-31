from tkinter import *
import random
from time import sleep
from math import sqrt


fire_chance = 0.0000005
distance_threshold = 5
amount_trees = 1000000000000
sleep_time =0.0

class Window():
    def __init__(self):
        self.root = Tk()
        root = self.root
        root.bind("<Configure>",self.resize)
        root.geometry("800x700")  
        root.update_idletasks()
        self.x_size = root.winfo_width()
        self.y_size = root.winfo_height()

        
        self.canvas = Canvas(root, background="white", )
        self.canvas.pack(fill=BOTH, expand=True, side=LEFT)

        self.sidebar = Frame(root, width=150, bg="ivory")
        self.sidebar.pack(side=RIGHT, fill = Y)
        self.sidebar.pack_propagate(False)

        Label(self.sidebar, text="Settings:").pack(padx=10, pady= 10)

        Label(self.sidebar,text="Fire chance:").pack()
        self.input_fire = Entry(self.sidebar)
        self.input_fire.insert(0,format(fire_chance *100,"f") + "%")
        self.input_fire.pack()

        Label(self.sidebar,text="Delay (s):").pack()
        self.input_delay = Entry(self.sidebar)
        self.input_delay.insert(0,format(sleep_time,"f"))
        self.input_delay.pack()

        Label(self.sidebar,text="fire spread:").pack()
        self.input_spread = Entry(self.sidebar)
        self.input_spread.insert(0,distance_threshold)
        self.input_spread.pack()

        Button(self.sidebar, text="Confirm",command=self.update).pack()
        Button(self.sidebar, text="reset",command=self.clear).pack()
        root.title("forest fire simulator")

    def update(self):
            global fire_chance, distance_threshold,sleep_time
            fire_chance_temp = self.input_fire.get()

            if "%" in fire_chance_temp:
                fire_chance = float(fire_chance_temp[:-1])/100
            else:
                fire_chance = float(fire_chance_temp)
            sleep_time = float(self.input_delay.get())
            distance_threshold = float(self.input_spread.get())

    def clear(self):
        trees.clear()
        Burned_trees.clear()
        self.resize()
    
    def resize(self, event = None):
        self.x_size = self.canvas.winfo_width()
        self.y_size = self.canvas.winfo_height()
        self.canvas.delete("all")
        for tree in trees:
            self.plot(tree)


    def plot(self, tree, fire = False):
        x, y = tree.x , tree.y
        x = x/250*self.x_size
        y = y/250*self.y_size
        if not fire:
            self.canvas.create_oval(x-5, y-5, x+5, y+5, fill="green", outline="green")
        else:
            self.canvas.create_oval(x-5, y-5, x+5, y+5, fill="red", outline="red")

    def delete_tree(self,tree):
        x, y = tree.x , tree.y
        x = x/250*self.x_size
        y = y/250*self.y_size
        self.canvas.create_oval(x-5, y-5, x+5, y+5, fill="white", outline="white")
        #self.canvas.create_text(x,y,text="x")

class Tree():
    def __init__(self,x,y):
        self.x = x
        self.y = y 
        self.fire = False

    def set_fire(self):
        self.fire = True
        

window = Window()
trees = []
Burned_trees = []



def find_range(start_tree):
    queue = [start_tree]
    while queue:
        tree = queue.pop(0)
        for tree_control in trees[:]:
            distance = sqrt(
                (tree.x - tree_control.x) ** 2 +
                (tree.y - tree_control.y) ** 2
            )
            if distance < distance_threshold:
                tree_control.set_fire()
                if trees == []:
                    queue = []
                    break
                trees.remove(tree_control)
                Burned_trees.append(tree_control)
                window.plot(tree_control, True)
                window.root.update()
                sleep(sleep_time / 5)
                queue.append(tree_control)


    delete(Burned_trees)
    Burned_trees.clear()

def delete(list):
    for tree in list:
        window.delete_tree(tree)
    


for i in range(amount_trees):
    rand_x = random.randint(0, 250)
    rand_y = random.randint(0,250)
    tree = Tree(rand_x,rand_y)
    window.plot(tree)
    sleep(sleep_time)
    window.root.update()
    trees.append(tree)
    for tree in trees:
        rand_chance = random.random()
        if fire_chance > rand_chance:
            tree.set_fire()
            trees.remove(tree)
            Burned_trees.append(tree)
            window.plot(tree,True)
            find_range(tree)
            







window.root.mainloop()