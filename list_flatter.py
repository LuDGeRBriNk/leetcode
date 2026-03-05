# The task: Write a function flatten_grid(matrix) that takes a list of lists and returns one long list of all the elements.
def flatten_grid(matrix):
    result = []
    for a in matrix:
        for b in a:
            result.append(b)
    return result
    #return [b for a in matrix for b in a]


###### TESTING #####
matrix = [[0,2,4,6,8,10],[1,3,5,7,9],["a","b","c"]]

print(flatten_grid(matrix))