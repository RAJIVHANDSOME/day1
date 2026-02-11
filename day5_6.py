# | Aspect                           | Java                          | Python                        |
# | -------------------------------- | ----------------------------- | ----------------------------- |
# | Pre-declare exception (`throws`) | ✅ Only for checked exceptions | ❌ Not required at all         |
# | Catch specific exception         | ✅ `catch (IOException e)`     | ✅ `except ZeroDivisionError:` |
# | Catch any exception              | ✅ `catch (Exception e)`       | ✅ `except:`                   |

def func1():
    try:
        a = int(input("Enter a number: "))
        b = int(input("Enter another number: "))
        print("Result:", a / b)
    except ValueError:
        print("only nums allowed")
    except ZeroDivisionError:
        print("b!=0")
    except Exception as e:
        print(f"unknown err {e}")
    finally:
        print("This runs no matter what.")
func1()
#🔼 Raising exceptions - Use raise to manually throw an exception.
age = -1
if age < 0:
    raise ValueError("Age can't be negative")

#### File I/O in Python  #########


f = open("filename.txt", "mode")
# mode can be:
# "r" → read
# "w" → write (overwrite)
# "a" → append
# "rb"/"wb" → binary modes

# using "with" also works for file i/o
#  Traditional File Handling (without with):
# f = open("example.txt", "r")
# data = f.read()
# f.close()  # You MUST remember to do this
#####
# with open("example.txt", "r") as f:
#     data = f.read()
# File is automatically closed here — even if an error occurs inside the block!
#####
# It works with any object that supports the "context manager protocol" — i.e., it has __enter__() and __exit__() methods.
# Examples:
# File I/O
# Opening a database connection
# Acquiring a threading lock
# Starting a session in requests

# | **Method**              | **What it returns**            | **Reads whole file at once?** | **Newlines (`\n`) included?** | **Need `line.strip()`?** | **Memory Efficient?** | **Usage**                                            |
# | ----------------------- | ------------------------------ | ----------------------------- | ----------------------------- | ------------------------ | --------------------- | ---------------------------------------------------- |
# | `for line in f:`        | Iterator (1 line at a time)    | ❌ No                          | ✅ Yes                         | ✅ Yes                    | ✅ Yes                 | Best for large files and simple line-by-line reading |
# | `f.read()`              | One large string               | ✅ Yes                         | ✅ Yes (in string)             | ✅ Yes (if splitting)     | ❌ No                  | Use when you need the whole content as one block     |
# | `f.readlines()`         | List of lines (each with `\n`) | ✅ Yes                         | ✅ Yes                         | ✅ Yes                    | ❌ No                  | Use when you want all lines at once (e.g., by index) |
# | `f.read().splitlines()` | List of lines (without `\n`)   | ✅ Yes                         | ❌ No                          | ❌ No                     | ❌ No                  | Use when you want a clean list of lines              |

# | Method                        | Description                       |
# | ----------------------------- | --------------------------------- |
# | `read()`                      | Reads entire file as string       |
# | `readline()`                  | Reads one line at a time          |
# | `readlines()`                 | Returns a list of lines           |
# | `write(string)`               | Writes string to file             |
# | `writelines(list_of_strings)` | Writes multiple lines             |
# | `close()`                     | Closes file (if not using `with`) |
# | `seek(offset)`                | Move pointer to offset            |
# | `tell()`                      | Current pointer position          |

#reading
# with open("example.txt", "r") as f:
#1     data = f.read() #Reads the entire file into a single string
#2     for line in f:   #reads line to line
#          print(line.strip())  #needed bcoz line is having \n at end
#3     for line in f.readlines(): # returns entrie then splits as list of string\n
#          print(line.strip())
#4     for line in f.read().splitlines(): # returns entrie then split using splitlines
#          print(line) #no neeed of strip(which removes st & end spaces)

# f.readline() - Reads one line at a time from the file - If the file has multiple lines, call f.readline() again to get the next line.
# lstrip() – removes from the left only
# rstrip() – removes from the right only

#writing
# with open("data.txt","w"): #w - overwrite on old data
#     f.write("fasdfads")

#append
# with open("data.txt","a"): #a- appends at end , no operationn to append at 1st ,but simulate using 1st read and write(append data+old data)
#     f.append("dfada")

