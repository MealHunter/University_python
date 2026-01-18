#字符串的替换
a="as1234567"

print(a.strip("as"))#strip去掉首尾指定字符
print(a.lstrip("as"))#lstrip左边
print(a.rstrip("as"))#rstrip从右边开始
print(a.replace("as","dd"))#replace替换

b="ni  bb  ss"
print(b.expandtabs(1))#expandtabs用空格取代tab键