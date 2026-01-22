import numpy as np

a = np.array([10,20,30,40,50,60])
print(a[1:5])#index 1 to 4 means they print 20,30,40,50
print(a[:5])# 0-4 means they print 10,20,30,40,50
print(a[::2])#every second element means they print 10,30,50
print(a[::-1])#reverse element means they print 60,50,40,30,20,10