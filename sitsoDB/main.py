import inspect 
import pandas
import os

   
class Item:
    def __init__(self):
        self.standard = {
        
        }
        self.series = []
        self.shelf = {
        
        }
        frame = inspect.stack()[1] #gets the directory where this class was instantiated
        self.current_dir0 = os.path.dirname(frame.filename) #represents the path where this module was instantiated
        self.current_dir1 = os.path.dirname(__file__) #represents the path of this module
        
    def load_data(self) -> None:
        """Loads csv data into this file and the current file directory where the class is instantiated.\n
        This loads data into the *shelf, series and standard* data structures.  
        *This func is ran automatically and theres no need to run it.*
        """
        #to load shelf
        shelf_csv_path0 = os.path.join(self.current_dir0, 'shelfDB.csv')
        ####
        shelf_csv_path1 = os.path.join(self.current_dir1, "shelfDB.csv")
        try:
            shelf = pandas.read_csv(shelf_csv_path0)
        except:
            shelf = pandas.read_csv(shelf_csv_path1)
        names = shelf['name'].to_list()
        ####
        filtered_names = [name for name in names if name != 'name']
        for name in filtered_names:
            dt = shelf[shelf['name'] == name] #picks the 'name' row out

            if name not in self.shelf: #if name not in dictionary, creates a new 'name' and assigns its row data
                self.shelf[name] = {dt['keys'].iloc[0]:dt['values'].iloc[0]} #load the first data
                for inx in range(len(dt['keys'])-1):
                    self.shelf[name].update({dt['keys'].iloc[inx+1]:dt['values'].iloc[inx+1]}) #load the rest of the data belonging to the row retrieved
                    
        #to load series
        series_csv_path0 = os.path.join(self.current_dir0, "seriesDB.csv")
        ####
        series_csv_path1 = os.path.join(self.current_dir1, "seriesDB.csv")
        try:
            series = pandas.read_csv(series_csv_path0)
        except:
            series = pandas.read_csv(series_csv_path1)
        data_series = series["0"].to_list()
        for element in data_series:
            self.series.append(element) 
       
        #to load standard
        standard_csv_path0 = os.path.join(self.current_dir0, 'standardDB.csv')
        ####
        standard_csv_path1 = os.path.join(self.current_dir1, "standardDB.csv")
        try:
            standard = pandas.read_csv(standard_csv_path0)
        except:
            standard = pandas.read_csv(standard_csv_path1)
        keys = standard['keys'].to_list()
        values = standard['values'].to_list()
        standard_db = dict(zip(keys, values))
        #to remove "keys"
        keys_to_delete = ['keys']
        for key in keys_to_delete:
            if key in standard_db:
                del standard_db[key]
        self.standard.update(standard_db)
        
            
    def showdb(self, print_terminal: bool= True) -> dict | list | dict:
        """Shows the all data currently in the database in their different *data structures*.
        - Standard
        - Series
        - Shelf\n
        **print_terminal** = *True* | by default is *True*, determines whether to output the database to the terminal or not.
        """
        self.load_data() #to load data into the file before showing the database
        if print_terminal == True:
            print("Standard -", self.standard)
            print("Series -", self.series)
            print("Shelf - ", self.shelf)
        return self.standard, self.series, self.shelf
        
        
    def add_item(self, dtype: str, name: str | None, mode: str ="w", *args, **kwargs) -> None:
        """Adds an item/data to the database.\n
        **dtype** = data structure eg. [shelf, series, standard]\n
        **name** = name of your structure to store as *(any string)*  
        *Note*: when adding *shelf* data, *name* is **required** but **not** for series and standard, hence *None* can be passed\n
        **mode** = w | by default, mode for updating file is *write(w)*  
        To add multiple *shelf* data the function must be called multiple of times and set **mode** as *a (append)*
        """
        if dtype == 'shelf' or dtype == 'sh':
            kwargs = { #unpacks the keys, values into a dictionary
                "keys":[key for key in kwargs.keys()],
                "values":[value for value in kwargs.values()]
            }  
            kwargs['name'] = f'{name}' #names the nested dictionary using your the name parameter
            shelf = pandas.DataFrame(kwargs) #uses pandas to create a nested dictionary
            shelf_csv_path = os.path.join(self.current_dir0, "shelfDB.csv") 
            shelf.to_csv(shelf_csv_path, mode=mode, header=True) #creates the csv file
            #### 
        elif dtype == 'series' or dtype == 'csv.s':

            data = pandas.Series(args) #creates a csv list for the series data structure
            series_csv_path = os.path.join(self.current_dir0, "seriesDB.csv")
            data.to_csv(series_csv_path, mode=mode, header=True)
            ####
        elif dtype == 'standard' or dtype == 'std':
            kwargs = {
                "keys":[key for key in kwargs.keys()],
                "values":[value for value in kwargs.values()]
            }  
            shelf = pandas.DataFrame(kwargs)
            standard_csv_path = os.path.join(self.current_dir0, "standardDB.csv")
            shelf.to_csv(standard_csv_path, mode=mode, header=True)
            
    def export(self,dtype: str ,name: str, *args, **kwargs) -> None:
        """Exports data in csv format to your current directory.\n
        *Note*: when specifing file path use forward-slashes *('\\).*  
        **dtype** = data structure eg. [shelf, series, standard\n 
        **name** = name of custom name of the file you are exporting.
        """
        dtype_abv = ["sh","shelf","standard","std"] #all data structure abbreviations
        table = {
            "keys": [],
            "values": []
        }
        for k,v in kwargs.items(): #unpacks the key,values into the table
            table["keys"].append(k)
            table["values"].append(v)
        if dtype in dtype_abv:
            data = pandas.DataFrame(table)
            path = os.path.join(self.current_dir0, name +".csv") #joins the csv file to the path
            data.to_csv(path, mode='w', index=True)
        elif dtype == "series" or dtype == "csv.s":
            data = pandas.Series(args)
            path = os.path.join(self.current_dir0, name +".csv")
            data.to_csv(path, mode='w', index=True)
                        
    def get_item(self, dtype: str, name: str) -> any:
        """Searches the entire database created and pulls details for requested item/data.\n
        **dtype** = data structure eg. [shelf, series, standard]\n
        **name** = name of item/data you are requesting.
        """
        self.load_data()
        if dtype == 'shelf' or dtype == 'sh':
            #get name in shelf dtype
            results = self.shelf.get(name, 'Not Found') #uses the pandas get func to find the item
            print(f"item: {name: <3} | data: {str(results): <5}")
        elif dtype == 'series' or dtype == 'csv.s':
            #get element in series dtype
            try:
                element = self.series.index(name) #gets the index of the item in the list
                results = self.series[element] #uses indexing to find the exact item
                print(f"dtype: series | data: {str(results): <5}")
            except:
                print('Not Found')
        elif dtype == 'standard' or dtype == 'std':
            #get key in standard dtype
            results = self.standard.get(name, "Not Found")
            print(f"item: {name: <3} | data: {str(results): <5}")
        return results

        
    def remove_item(self, dtype: str, name: str) -> None:
        """Deletes data from the database.\n
        **dtype** = data structure eg. [shelf, series, standard]\n
        **name** = name of item/data you want to delete.
        """
        self.load_data()
        if dtype == 'shelf' or dtype == 'sh':
            #to remove item in shelf
            try: #tries to remove the item using pop
                self.shelf.pop(name)
                shelf_csv_path = os.path.join(self.current_dir0, "shelfDB.csv")
                shelf = pandas.read_csv(shelf_csv_path)
                shelf = shelf.drop(shelf[shelf['name'] == name].index) #rebuilds the data sturture excluding the removed data
                shelf.to_csv(shelf_csv_path)
            except:
                print(f'Item not Found to remove')
        elif dtype == 'series' or dtype == 'csv.s':
            
            #to remove item in series
            try:
                element = self.series.index(name)
                series_csv_path = os.path.join(self.current_dir0, "seriesDB.csv")
                del self.series[element]
                series = pandas.read_csv(series_csv_path)
                series = series.drop(series[series['0'] == name].index)
                series.to_csv(series_csv_path)
            except:
                print('Item not Found to Remove')
        elif dtype == 'standard' or dtype == 'std': 
            #to remove item in standard
            try:
                self.standard.pop(name)
                standard_csv_path = os.path.join(self.current_dir0, "standardDB.csv")
                standard = pandas.read_csv(standard_csv_path)
                standard = standard.drop(standard[standard['keys'] == name].index)
                standard.to_csv(standard_csv_path)
            except:
                print('Item not Found to Remove')
#https://github.com/oxsitso7