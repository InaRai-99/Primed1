import math

from My_Package import My_Module
from My_Package.My_Module import my_function
def basic_import():
    print(math.sqrt(88))
    print(math.pi)

from datetime import datetime
def specific_import():
    datetime.now()
    print(datetime.now)

import json as j
def alias_import():
    data = {'a': 1, 'b': 2}
    json_data = j.dumps(data)
    print(json_data)

def custom_module_import():
    from my_module import greet
    greet('Student')
    
import sys
print(sys.path)


def package_import():
    from My_Package.Sub_Module import func_in_sub
    func_in_sub
    

def main_block():
    def my_function():
        print("Function called")
if __name__ == "__main__":
    print("This script is being run directly.")
    my_function()
    
def simple_package_import():
    from My_Package import My_Module
    My_Module.my_function()

import sys
sys.path.append('/path/to/My_Package')
import My_Package

def relative_import_example():
    from My_Package import Utils
    Utils.helper_function()