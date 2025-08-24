import re
from string import punctuation as punt
'''
1.
'''
def convertCase(strs):
     
     return strs.casefold()
print(convertCase('HelLo'))


'''
2.
'''
def caseFolding(strs):
    return strs.swapcase()

print(caseFolding('HeLLo WoRLd'))

'''
3.
'''
def upperCaseRemoval(strs):
     #convert string to list
     
     arr=[x for x in strs]
    
     results=[]
     for letter in arr:
          #print(arr[index])
          
          if letter.islower():
               results.append(letter)
          
     return ''.join(results)
print(upperCaseRemoval('HelloWorld'))

'''
4.
'''
def CaseCount(strs):
     #convert string to list
     
     arr=[x for x in strs]
    
     lowercase_letter=[]
     uppercase_letter=[]
     for letter in arr:
          #print(arr[index])
          
          if letter.islower():
               lowercase_letter.append(letter)
          if letter.isupper():
               uppercase_letter.append(letter)
          
     return f'Uppercase: {len(uppercase_letter)}, Lowercase: {len(lowercase_letter)}'

print(CaseCount('EngiNEEr'))


'''
5.
'''

def nonLetterRemoval(strs):
          #convert string to list
     
         regex=re.sub(r'[^a-zA-Z]','',strs)
         return regex
print(nonLetterRemoval('Data-=driven@2025'))


'''
6.
'''
import math

def calculate_triangle_area(a, b, c):
    # Calculate the semi-perimeter
    s = (a + b + c) / 2
    
    # Calculate the area using Heron's formula
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    
    return area

# Example usage:
a = 3
b = 4
c = 5
area = calculate_triangle_area(a, b, c)
print(f"The area of the triangle is: {area:.1f}")
'''
7.
'''

def namesList(arr=[]):
      names=[x.split(' ') for x in arr]
      print(names)
      print('_'*63,"\n") 
      print('|'.ljust(5),' First Name '.ljust(20),'|'.center(10),' Last Name '.rjust(15),'|'.rjust(10))
      
      print('_'*63,"\n")
      for firstname,lastname in names:
          print('|'.ljust(5),firstname.title().ljust(20),'|'.center(10),lastname.title().rjust(15),'|'.rjust(10))
          print('_'*63,"\n") 
      
namesList(['asamoaj jon','kofi owusu','ama ansah'])



'''
8.
'''

def trips(strs):
     letters=[x for x in strs.strip()]
     for x in letters:
          if x in punt:
               xind=letters.index(x)
               letters[xind]=""
     return ''.join(letters).replace(' ','')

print(trips(' Hello, World! '))