import colorama
help(colorama) 
print(dir(colorama))

for elem in dir(colorama):
  help(getattr(colorama, elem))