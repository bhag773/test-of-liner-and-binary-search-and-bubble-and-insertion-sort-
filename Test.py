# Test
# Gurbhag Sandhu
# 9 December 2025
# AS Computer Science

def linear_search():
    w_list = [1,6,54,33,6,76,44,57,55,86,55]
    found = False
    search_term = 55

    for x in range(len(w_list)):
        if search_term == w_list[x]:
            found = True

    if found:
        return "Found data item"
    else:
        return " NOT Found data item"

        
    

def binary_search():
    w_list = [1,4,6,55,68,79,89,91,95,98]
    found = False
    search_term = 91
    first = 0
    last = len(w_list) - 1

    while found == False and last >= first:
        mid = (first + last) // 2

        if search_term == w_list[mid]:
            found = True
            break
        if search_term > w_list[mid]:
            first = mid + 1
        else:
            last = mid - 1

    if found:
        return "Found data item"
    else:
        return " NOT Found data item"



def bubble_sort():
    try:
        items = [1,4,6,3,8,5,7]
        n = len(items) - 1

        for x in range(0,n):
            for index in range(0,n):
                if items[index] > items[index + 1]:
                    items[index], items[index+1] = items[index+1],items[index]
        return items
        
           
    except Exception as e:
        print("Error occurred:", e )


def insertion_sort():
    try:
        items = [1,6,3,8,1,36,29,16,12,94,56]
        len_items = len(items)
        

        for index in range(1,len_items):
            current = items[index]
            index2 = index

            while index2 > 0 and items[index2 - 1] > current:
                items[index2] = items[index2 - 1]
                index2 = index2 - 1
            items[index2] = current
        
        return items
        
    except Exception as e:
        print("Error occurred:", e )


def main():
    try:
        print(insertion_sort())
        print(bubble_sort())
        print(binary_search())
        print(linear_search())
    except Exception as e:
        print("Error occurred:", e )    

if (__name__ == "__main__"):
    main()


