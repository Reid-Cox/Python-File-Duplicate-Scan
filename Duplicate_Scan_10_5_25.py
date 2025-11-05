import hashlib
import csv
from datetime import datetime
from operator import index
import os

path = r'C:\Users\2020r\OneDrive\Documents\test'

#Builds an object that has file_name, hash value, filepath, and file extension
class File_Information:
    def __init__(self, file_name, file_path):
        self.file_name = file_name
        self.file_hash_value = self.get_file_hash_value(file_path)
        self.file_extention = self.get_file_extention(file_name)
        self.file_path = file_path

    def get_file_extention(self, file_name):
        temp_file_extentions = ''
        for char in reversed(file_name):
          if char == '.':
              return temp_file_extentions[::-1]
          temp_file_extentions += char
        return 'None'

    def get_file_hash_value(self, file_path):
        hash_func = getattr(hashlib, 'md5')()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_func.update(chunk)
        return hash_func.hexdigest()

    def __getitem__(self):
        return "File name: " + self.file_name + " | File extention: " + self.file_extention + " | File path: " + self.file_path + " | File's MD5 hash: " + self.file_hash_value

# builds an array that contains all "File Information" objects in nested arrays that share the same file extension
class File_Value_Array:
    def __init__(self):
        self.Array = []

    def add_array(self, object, sort_parameter):
        for i in range(len(self.Array)):
            if self.Array[i][0] == sort_parameter:
                self.Array[i].append(object)
                return None
        self.Array.append(self.create_array(object, sort_parameter))
        self.Array[(len(self.Array)-1)].append(object)

    def create_array(self, object, sort_parameter):
        file_type_array = [sort_parameter]
        return file_type_array

    def __getArray__(self):
        return self.Array

    def __getitem__(self, first_array, second_array):
        return self.Array[first_array][second_array]

#Duplicate object creation
class File_Dulpicates:
    def __init__(self, file_information):
        self.list_of_duplicates = [file_information]
        self.duplicate_flag = ''

    def compare_duplicates(self, file_information):
        if file_information.file_name == self.list_of_duplicates[0].file_name and file_information.file_hash_value != self.list_of_duplicates[0].file_hash_value :
            self.list_of_duplicates.append(file_information)
            self.duplicate_flag = "Same file names, different file contents"
            return True
        elif file_information.file_name != self.list_of_duplicates[0].file_name and file_information.file_hash_value == self.list_of_duplicates[0].file_hash_value:
            self.list_of_duplicates.append(file_information)
            self.duplicate_flag = "Different file names, Same file contents"
            return True
        elif file_information.file_name == self.list_of_duplicates[0].file_name and file_information.file_hash_value == self.list_of_duplicates[0].file_hash_value:
            self.list_of_duplicates.append(file_information)
            self.duplicate_flag = "Same file names, Same file contents"
            return True
        elif file_information.file_name.upper() == self.list_of_duplicates[0].file_name.upper() and file_information.file_name != self.list_of_duplicates[0].file_name.upper() and file_information.file_hash_value != self.list_of_duplicates[0].file_hash_value:
            self.list_of_duplicates.append(file_information)
            self.duplicate_flag = "Different case of file names, Different file contents"
        elif file_information.file_name.upper() == self.list_of_duplicates[0].file_name.upper() and file_information.file_name != self.list_of_duplicates[0].file_name.upper() and file_information.file_hash_value == self.list_of_duplicates[0].file_hash_value:
            self.list_of_duplicates.append(file_information)
            self.duplicate_flag = "Different case of file names, Same file contents"

        else:
            return False

    def __getitem__(self):
        string_builder = ''
        for duplicate in range(len(self.list_of_duplicates)):
            string_builder += self.list_of_duplicates[duplicate].__getitem__() + '\n'
        return  string_builder

#Fills a File_Value_Array with duplactes objects
class Sort_Duplicates:
    def __init__(self, file_value_array):
        self.sorted_file_array = file_value_array.__getArray__()
        self.duplicated_file_array = File_Value_Array()

        for first_array in range(len(self.sorted_file_array)):
            second_array = 1
            while second_array < len(self.sorted_file_array[first_array]):
                temp_duplicate = File_Dulpicates(self.sorted_file_array[first_array][second_array])
                self.sorted_file_array[first_array].pop(second_array)
                self.duplicated_file_array.add_array(temp_duplicate, temp_duplicate.duplicate_flag)
                second_array = second_array+1
                entry = 1
                while entry < len(self.sorted_file_array[first_array]):
                    if temp_duplicate.compare_duplicates(self.sorted_file_array[first_array][entry]):
                        self.sorted_file_array[first_array].pop(entry)
                    entry = entry+1
        self.__getitem__(self.duplicated_file_array)

    def __get_duplicate_array(self):
        return self.duplicated_file_array


    def __getitem__(self, duplicated_file_array):
        output_csv =Build_Output_File()
        output_csv.create_csv_file()
        self.array = self.duplicated_file_array.__getArray__()
        for first_array in range(len(self.array)):
            for second_array in range(1, len(self.array[first_array])):
                if len(self.array[first_array][second_array].list_of_duplicates) > 1:
                    file_total = 0
                    for duplicate in range(len(self.array[first_array][second_array].list_of_duplicates)):
                        output_csv.add_to_csv_file(self.duplicated_file_array.__getitem__(first_array, second_array).duplicate_flag , self.duplicated_file_array.__getitem__(first_array, second_array).list_of_duplicates[duplicate])
                        file_total = file_total + 1
                    output_csv.add_spacer_to_csv_file(file_total)

#Builds the output files for the scan
class Build_Output_File:
    def __init__(self):
        self.date_of_scan = datetime.now().strftime("%Y_%m_%d-%H_%M_%S")
        self.output_file_name = self.date_of_scan + "_Duplicate_Scan"
        #self.add_to_output_file("****************************************************" "\nOuptut file " + self.output_file_name + "was created")

    def add_to_output_file(self, value):
        with open(self.output_file_name + ".txt", "a") as f:
            f.write(value)


    def create_csv_file(self):
        with open(self.output_file_name + ".csv", 'a', newline='') as csvfile:
            fieldnames = ['Type of Duplicate', 'File Name', 'File Hash', 'File Path']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

    def add_to_csv_file(self, reason, value):
        with open(self.output_file_name + ".csv", 'a', newline='') as csvfile:
            fieldnames = ['Type of Duplicate', 'File Name', 'File Hash', 'File Path']
            data = [
                {'Type of Duplicate': reason, 'File Name': value.file_name, 'File Hash': value.file_hash_value, 'File Path': value.file_path} ]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writerows(data)

    def add_spacer_to_csv_file(self, file_total):
        with open(self.output_file_name + ".csv", 'a', newline='') as csvfile:
            fieldnames = ['Type of Duplicate', 'File Name', 'File Hash', 'File Path']
            data = [
                {'Type of Duplicate': 'Total number of duplicates ' + str(file_total), 'File Name': '', 'File Hash': '', 'File Path': ''} ]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writerows(data)

#builds a recursive walk function using a tree data structure to add all files into "File_Value_Array"
class Walk_Directory:
    def __init__(self, file_path):
        #self.output_file = Build_Output_File()
        self.Array = File_Value_Array()
        self.walk_dir(file_path)
        #self.__get_item_list_of_sorted_files__(self.Array, self.output_file)
        self.x = Sort_Duplicates(self.Array)



    def walk_dir(self, file_path):
        for entry in os.listdir(file_path):
            full_path = os.path.join(file_path, entry)
            #print(full_path)
            if os.path.isdir(full_path) and entry != ".git":
                self.walk_dir(full_path)
            elif os.path.isdir(full_path) and entry == ".git":
                print("")
            else:
                temp_file_object = File_Information(os.path.basename(full_path), full_path)
                self.Array.add_array(temp_file_object, temp_file_object.file_extention)

    def __get_Array__(self):
        return self.Array

    def __get_item_list_of_sorted_files__(self, Array, output_file):
        self.array = Array.__getArray__()
        file_total = 0
        for first_array in range(len(self.array)):
            output_file.add_to_output_file(("\nFiles with extention: " + Array.__getitem__(first_array, 0) + " Array Length: " + str(len(self.array[first_array])-1) + " \n"))
            #print("Files with extention: " + Array.__getitem__(first_array, 0) + " Array Length: " + str(len(self.array[first_array])-1))
            for second_array in range(1, len(self.array[first_array])):
                output_file.add_to_output_file(Array.__getitem__(first_array, second_array).__getitem__() + '\n')
        #        print(Array.__getitem__(first_array, second_array).__getitem__())
                file_total = file_total + 1
        output_file.add_to_output_file('\n****************************************'
              '\nTotal amount of files: ' + str(file_total))
        #print('\n****************************************'
        #      '\nTotal amount of files: ' + str(file_total))
        Sort_Duplicates(Array)

#must update for desired directory you want to scan
path = r'C:\Users\reid.cox\SourceTree\EBS'

TEST = Walk_Directory(path)
TEST.__get_Array__()