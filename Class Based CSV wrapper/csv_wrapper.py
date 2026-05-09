import csv

class CSV_wrapper:
    def __init__(self, file_path):
        """Initializes the CSV_wrapper object by reading the csv file at the specified file path and storing its contents in a list of lists 
        called csv_list."""
        self.file_path = file_path
        with open(self.file_path) as file:
            csv_reader = csv.reader(file)
            self.csv_list = list(csv_reader)
        self.columns = self.csv_list[0]

    def __str__(self):
        """Returns a string representation of the csv_list, where each row is on a new line and the values in each row are separated by commas."""
        return "\n".join([", ".join(row) for row in self.csv_list[:10]]) # Only show the first 10 rows for readability

    def __getitem__(self, key): # Be able to use [] to get rows and columns
        """Allows the user to access rows and columns of the csv_list using the [] operator. If the key is an integer, it will return the row 
        at that index (starting from 0)."""
        if type(key) == int:
            return self.csv_list[key + 1] 
        elif type(key) == str:
            if key in self.columns:
                index = self.columns.index(key)
                column = [row[index] for row in self.csv_list[1:]]
                return column
    
    def transpose(self):
        """Transposes the csv_list, meaning that the rows become columns and the columns become rows. This is done by creating a new list of 
        lists where the rows and columns are swapped, and then replacing the original csv_list with the new list."""
        # The idea is to create a new list of lists where the rows and columns are swapped
        new_list = []
        for index in range(len(self.columns)):
            new_list.append([row[index] for row in self.csv_list])
        self.csv_list = new_list
        return new_list

    def add(self, new_item):
        """Adds a new item to the csv_list. The new item should be a list of values that corresponds to the columns in the csv file. 
        If the new item is not a list or does not have the same number of values as the columns, it will not be added."""
        if isinstance(new_item, list) and len(new_item) == len(self.columns):
            self.csv_list.append(new_item)
        
    def save(self):
        """Saves the current state of the csv_list to the file path specified in the constructor"""
        with open(self.file_path, mode = "w") as save:
            writer = csv.writer(save)
            writer.writerows(self.csv_list)
            print("Saved to", self.file_path)


print(CSV_wrapper("Class Based CSV wrapper\Salary_Data.csv"))