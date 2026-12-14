#!/usr/bin/env python3

class Coffee:
    def __init__(self,size,price):
        self.size=size
        self.price = price
    @property
    def size(self):
        return self._size
    @size.setter
    def size(self ,value):
        if value in ["small","medium","large"]:
            self._size= value

        else:
            print("size must be Small, Medium,  Large")
            


    def tip(self,price):
        print("this coffee is great here is the tip")
        price+=1

capuchino =Coffee("medium",2.50)

capuchino.tip()

