def identify_weak_modules(student_marks, threshold):
    """
    Function to identify modules where a student is underperforming.
    
    Parameters:
    student_marks (list): List of marks for each module
    threshold (int or float): Minimum passing/acceptable score
    
    Returns:
    list: Indices of modules where the student scored below the threshold
    """
    weak_modules = []  

    for i in range(0, len(student_marks)): 
        if student_marks[i] < threshold: 
            weak_modules.append(i) 
        else:
            continue  

    return weak_modules


# Example usage
marks = [55, 72, 40, 90]
threshold = 60

weak_modules = identify_weak_modules(marks, threshold)
print("Weak Modules:", weak_modules)
