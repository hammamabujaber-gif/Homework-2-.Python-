import numpy as np

print('The array is : ')

arr = np.array([[10,30,20],[50,40,60],[90,80,70]])

print(arr , '\n')

print("============================================================================ \n ")

print('Q.(1) = indexing [2,0] :>>> ' , arr[2,0] , '\n')

print("============================================================================ \n ")

print('Q.(2) = slicing second column [:,1] :>>> ' , arr[:,1], '\n' )

print("============================================================================ \n ")

print('Q.(3) =  data type of the array elements (arr.dtype) :>>> ' , arr.dtype, '\n')

print("============================================================================ \n ")

print('Q.(4) = copy of the array and modify its first element .\n')

arr_copy = arr.copy()

print('The original array after copy ( arr_copy = arr.copy() ) : \n \n',arr_copy, '\n' )

arr_copy[0,0] = 1999

print('Modified copy of array (arr_copy[0,0] = 1999) : \n \n' , arr_copy, '\n' )

print("============================================================================\n")

print('Q.(5) = view of the array and modify its first element .\n ')

arr_view = arr.view()

print('The original array after view ( arr_view = arr.view() ) : \n \n',arr_view, '\n' )

arr_view[0,0] = 1999

print('Modified view of array (arr_view[0,0] = 1999) : \n \n' , arr_view, '\n' )

print("============================================================================ \n")

print('Q.(6) = Shape of the array (arr.shape) :>>> ' , arr.shape, '\n' )

print("============================================================================ \n")

print('Q.(7) = loop to print each element of the array along with its position (row and column) .\n' )

for i in range (arr.shape[0]) : #Rors
    for j in range (arr.shape[1]) : #Columns
        print(f'Element at row {i} , column {j} is {arr[i,j]} \n')

print("============================================================================ \n")

print('Q.(8) = new array with the same shape and join it with the original array both vertically and horizontally .\n' )

new_arr = np.array([[1,2,3],[4,5,6],[7,8,9]])

vertical_join = np.vstack((arr , new_arr))

print('vertical Join : \n' , vertical_join, '\n')

print("============================================================================ \n")

print('Q.(9) = Split the original array into three smaller arrays based on columns .\n' )

split_arr = np.hsplit(arr , 3)

for i , a in enumerate(split_arr):
    print(f'Array {i+1} : \n , {a} \n')

print("============================================================================ \n")

print('Q.(10) = Search for the position of the value 60 in the array . \n' )

position = np.where(arr == 60)

print('Value 60 at array : \n')

print(arr,'\n')

print(position,'\n')

print("============================================================================ \n")

print('Q.(11) = Sort each row of the array in ascending order . \n' )

sorted_arr = np.sort(arr)

print('Sorted array : \n')

print(sorted_arr,'\n')

print("============================================================================ \n")

print('Q.(12) = Use filtering to create a new array containing only elements greater than 50 . \n' )

filtered_arr = arr[arr > 50]

print('Filter array greater than 50 : \n')

print(arr,'\n')

print('Filtered array : \n')

print(filtered_arr,'\n')

print("============================================================================ \n")

print('Q.(13) = Generate a 2x3 array of random integers between 1 and 100 . \n' )

random_arr = np.random.randint(1,101, size = (2 , 3))

print('random 2 x 3 array : \n')

print(random_arr,'\n')

print("============================================================================ \n")

print('Q.(14) = Use a NumPy ufunc like np.add() or np.sqrt() on the original array and print the result . \n' )

add_result = np.add(arr , arr)

print('result of np.add(arr , arr) : \n')

print(arr,'\n')

print('Addition arrays ( + ) \n')

print(arr,'\n')

print('It Equals = ','\n')

print(add_result,'\n')