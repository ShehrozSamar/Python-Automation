import re

word = """
shahroz@gmail.com
shahroz@yahoo.com
xyz.com
me.com
afzal@gmail.com
jutt@hotmail.com
ramez@yahoo.com"""

pattern = r".+@+gmail+.com"
print(re.sub(pattern,'hotmail', word))