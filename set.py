set={2,4,5,3,5} #made a set
print(9 in set)
set.add("nikhil") # add a atom in set
print(set)
set2={"vivek","prajwal","om"} 
set.update(set2) # set2 added in set use the update keyword
print(set)
print(type(set)) #use type keyword for set type
print(len(set)) #use len keyword for find aset length
set4={45,6,4,4}
set5={433,123,333,343,444}
set3=set|set2|set4|set5 # "|" this line use for join amultiple sets
tuple=("aditya",390)
print(set3)
set6=set3.union(tuple) #union word use for join tuple and set
print(set6)
set4.update(set)
print(set4)