# Create Class
class Employee:

    # Initializing
    def __init__(self):
        print('Employee created')

    # Calling destructor
    def __del__(self):
        print("Destructor called")

def Created_obj():
    print('Making Object...')
    obj = Employee()
    print('function end...')
    return obj
print('Calling Create_obj() function...')
obj = Created_obj()
print('Program End...')