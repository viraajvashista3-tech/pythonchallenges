cycle1=10
cycle2=20
cycle3=30

mean = (cycle1 + cycle2 + cycle3) / 3
print("The mean speed of all cyclists is:" ,mean)
if mean > cycle1 and mean > cycle2 and mean > cycle3:
    print("%d is higher than all of the cyclists speed %d,%d,%d"%(mean,cycle1,cycle2,cycle3))
elif mean > cycle1 and mean > cycle2:
    print("%d is higher than %d,%d"%(mean,cycle1,cycle2))
elif mean > cycle2 and mean > cycle3:
    print("%d is higher than %d,%d"%(mean,cycle2,cycle3))
elif mean > cycle1 and mean > cycle3:
    print("%d is higher than %d,%d"%(mean,cycle1,cycle3))
elif mean > cycle1:
    print("%d is higher than %d"%(mean,cycle1))
elif mean > cycle2:
    print("%d is higher than %d"%(mean,cycle2))
elif mean > cycle3:
    print("%d is higher than %d"%(mean,cycle3))
else:
    print("Invalid input")