#字符串的搜索
str2="ni ok hello ok why"

print(str2.find("ok"))#find从左向右查找
print(str2.rfind("ok"))#rfind从右向左查找
print(str2.find("ok2"))#find找不到时返回-1