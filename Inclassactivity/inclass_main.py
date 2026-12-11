import statistics 
 

def falingGrades(noWork, justgrades):
    """determines what percent of the class did not recivie a passing score"""
    num_students = 0
    for grade in justgrades:
        if grade <= 70:
            num_students = num_students+1
    totalfailures = ((noWork+num_students)/20) * 100
    failures =((num_students/(20-noWork)))*100

    
    return totalfailures, failures

def median_mean(prunedict):
    """uses list to get the median and mean of all students"""
    
    #gets a mean of all the pruned grades
    i = 0
    total =0
    for elem in prunedict:
        grade = prunedict.get(elem)
        total += grade
        i += 1
    print("Mean:", total/i)
    
    #make all the grades into a list
    justgrades =[]
    for elem in prunedict:
        grade = prunedict.get(elem)
        justgrades.append(grade)
        
    res = statistics.median(justgrades) 
    print("Median:", res)
    
    #returns justgrades list back ot main so it can be used in other functions
    return justgrades


def prune_grades(simpledict):
    """makes a new dictionary NOT including people who did not submit work by using the function .update()"""
    #create a new empty dictonary that will contain our pruned grades
    prunedict ={}
    submitted=0
    
    #create a for loop that will go through each key value pair and determine if the value = 0
    for elem in simpledict:
        grade = simpledict.get(elem)
        
        #if x does not equal zero, that means the student submitted work and should be a part of pruned grades dictonary
        if grade != "0":
            submitted = submitted +1
            prunedict.update({elem: int(grade)})
    
    #return prune dict to main and a noWork variable that is the # of students who submitted no work
    noWork = 20-submitted
    return prunedict, noWork

def get_file():
    """reads .csv file and compiles each grade/name into a dictioanry"""
    
    #first, open the file and use read() to add all names and grades into the variable, contents
    grade_file = open("Grades for csc110.csv", "r")
    contents = grade_file.read()
    
    #make sure to close the file
    grade_file.close()
    
    #create a new placeholder dictonary
    simpledict={}
    
    #split the contents by new line to seperate names
    gradelist = contents.split("\n")
   
    #in a dictorary make every key<name> = value<grade> using a for loop
    #uses ranges [0:20] b/c the csv file has a blank line
    for elem in gradelist[0:20]:
        newlist = elem.split(",")
        simpledict[newlist[0]]= newlist[1]
    
    #returns simpledict to main
    return simpledict
   
      
   
def main():
    simpledict = get_file()
    prunedict, noWork = prune_grades(simpledict)
    justgrades = median_mean(prunedict)
    totalfailures, failures =falingGrades(noWork, justgrades)
    print("Not passing total: ", totalfailures, "% of class","\nNot passing submitted:", failures, "%")
    
if __name__ == "__main__":
    main()