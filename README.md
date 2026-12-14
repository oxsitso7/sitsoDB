# sitsoDB - A Data Management Library
**sitsoDB** is a python library uploaded on PyPi *(Python Packing Index)* and can be installed from the terminal using the command `pip install sitsoDB`. This project was greatly insipred by the [Pandas Python library](https://github.com/pandas-dev/pandas) and is a learning project for myself i wanted to share, this was built by a 15 yo btw :) *(now 17 :)*

## How To Use
This project has **6 funtions** of which **1** is **not** needed in your personal project because it is automatically called by the system when needed.  

- ### Importing sitsoDB
After installing the package, first import it *ie.* 
```python
import sitsoDB 
```
or you can use an alias if youre lazy like me:
```python
import sitsoDB as sdb
```
***NOTE:*** Now, because this is a learning project, it isn't as optimized as well knowned libraries out there, so you would have to **assign the entire package to a variable** and call its functions from it. I hope you can pardon me as im still learning *ie.* 
```python
data = sitsoDB.Item()
```

- ### Data Structures

This library works with only three data structures being:  
- shelf - `{ { } }`

- series - `[ ]`

- standard - `{ }`

- ### Parameter Overview for Functions
  - `dtype`: `str` - it specifies the data structure you want to use/are using. There are only three data structures which are *shelf, series, standard*.

  - `name`:`str` - specifies the name of your datatype especially required for **shelf** data but not series and standard. Hence ***None*** can be passed.

  - `mode`:`str` - specifies the mode to write to the file, by default this is set to *write* `"w"`.

  - `*args` - unpacking list.

  - `*kwargs` - unpacking key, vaules *(dictionary)*.



- ### Functions
1. `showdb()`
```python
.showdb(print_terminal: bool= True) -> dict | list | dict:
```
returns a dictionary or list.    
`print_terminal` `=` `True`, by default is 
set to `True`.  
This parameter checks whether to print the database to the terminal or not.  
It also returns both `dict` and `list` when assigned to a variable.

2. `add_items()`
```python
.add_item(dtype: str, name: str | None, mode: str ="w", *args, **kwargs) -> None:
```
Used to update your database with data, parameters are explained at the **Parameter Overview**.  

3. `export()`
```python
.export(dtype: str ,name: str, *args, **kwargs) -> None:
```
Creates a `.csv` file out of the data you are exporting using *name* parameter for file name.  

4. `get_item()`
```python
.get_item(dtype: str, name: str) -> any:
```
Can return any data type. Searches the entire database with the name parameter and pulls the details. The engine of this function is the Pandas `get` function.  

5. `remove_item()`
```python
.remove_item(dtype: str, name: str) -> None:
```
Returns no vaule, main purpose of this is to delete data from the database.  

6. `*load_data()`
This function is automatically run when needed. Loads data into the file to enable reading, outputing.  

## Contact and Contrubution
All contributions, bug reports, bug fixes, documentation improvements and ideas are very much welcome.

Wanna contact me personally?  
`email`:`manassekpormegbe@gmail.com`  
 
Check my profile for social handles and more of my projects ;)  


# Thank You ❤️ :)