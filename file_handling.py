'''#file handling
#write
a=open("chandra.txt","w")
a.write("codegnan")
a.close()


a=open("chandra.txt","w")
a.write("data")
a.close()


#append()
a=open("chandra.txt","a")
a.write("\tpython")
a.close()


a=open("chandra.txt","w")
b=input()
a.write(b)
a.close()


a=open("chandra.txt","w")
a.write(input("data"))
a.close()


#readlines()
a=open("pooja.txt")
print(a.read())#it will display entire content
print(a.readline())#it will display frist line
print(a.readlines())#it will display with \n
print(a.read(6))#it will displayno.of characters'''


#writelines()->it makes every object side by side
a=open("chandra.txt","w")
b=["saanvi","monali","bhanu","rekha","kavya"]
a.writelines("\n".join(b))
a.close()


