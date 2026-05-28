from turtle import *


bgcolor('black')
setup(800, 600)


colors = ['green', 'red', 'blue']


speed(0)
right(45)


for i in range(150):
    pencolor(colors[i % 3])
    circle(30)
    
    if 7 < i < 62:
        left(5)
    if 80 < i < 133:
        right(5)
        
    if i < 80:
        forward(10)
    else:
        forward(5)

done()