# String Slicing - Practice Questions (20 Questions) 
# Use the following string for Questions 1–20: 
# s = "PythonProgramming" 
# 1. Write a slice to print 'Python'. 
s = "PythonProgramming"
print(s[:6])
# 2. Write a slice to print 'Programming'. 
s = "PythonProgramming"
print(s[6:])
# 3. Print the first 10 characters. 
s = "PythonProgramming"
print(s[:10])
# 4. Print the last 7 characters. 
s = "PythonProgramming"
print(s[-7:])
# 5. Print every 2nd character. 
s = "PythonProgramming"
print(s[::2])
# 6. Print every 3rd character. 
s = "PythonProgramming"
print(s[::3])
# 7. Print characters from index 1 to 12 with skip 2. 
s = "PythonProgramming"
print(s[1:13:2])
# 8. Print characters from index 0 to 15 with skip 4. 
s = "PythonProgramming"
print(s[0:16:4])    
# 9. Print characters from index 2 to end with skip 3. 
s = "PythonProgramming"
print(s[2::3])
# 10. Print characters from beginning to index 14 with skip 2.
s = "PythonProgramming"
print(s[0:14:2])
# 11. Print the last 5 characters using negative indexing. 
s = "PythonProgramming"
print(s[-5:])
# 12. Print 'gram' using negative slicing only. 
s = "PythonProgramming"
print(s[-8:-4])
# 13. Reverse the string using slicing. 
s = "PythonProgramming"
print(s[::-1])
# 14. Print every 2nd character from right to left. 
s = "PythonProgramming"
print(s[::-2])
# 15. Print characters from index -1 to -10 with step -2. 
s = "PythonProgramming"
print(s[-1:-10:-2])
# 16. What is the output of: print(s[5:2]) ? 
s = "PythonProgramming"
print(s[5:2])
# Python 
# 17. What is the output of: print(s[5:2:-1]) ? 
s = "PythonProgramming"
print(s[5:2:-1])
# 18. What is the output of: print(s[-3:-10]) ? 
s = "PythonProgramming"
print(s[-3:-10])
# 19. What is the output of: print(s[-3:-10:-1]) ? 
s = "PythonProgramming"
print(s[-3:-10:-1]) 
# 20. What is the output of: print(s[::0]) ?
s = "PythonProgramming"
print(s[::0])