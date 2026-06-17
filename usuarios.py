class myClass:
    def __init__(self,nombre,edad = 20):
        self.nombre = nombre
        self.edad= edad


p1 = myClass("juan")
p2 = myClass("maria",25)





class myClass2:
    def __init__(self,nombre,edad,pais,ciudad,profesion):
        self.nombre = nombre
        self.edad= edad
        self.pais = pais
        self.ciudad = ciudad
        self.profesion = profesion

p1 = myClass2("juan",20,"colombia","sogamoso","programador")




class Person:
  def __init__(myobject, name, age):
    myobject.name = name
    myobject.age = age

  def greet(abc):
    print("mi nombre es  " + abc.name)

p1 = Person("juan carlos", 20)
p1.greet()