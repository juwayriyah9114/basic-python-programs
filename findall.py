import re
input_str="this is sample string1"
pattern=r"[i][a-z]"
result=re.findall(pattern,input_str)
print(result)
