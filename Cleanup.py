import fnmatch
import os
import re
import urllib

root_directory = "/Users/michaelmontgomery/Desktop/html2markdown/confluence-to-deveo-converter/markdown/AN/pages"
regex = r"(?=!).*(?<=[.png,.jpg,.jpeg])"
li = []

for file in os.listdir(root_directory):
    if fnmatch.fnmatch(file, '*.md'):
        with open(os.path.join(root_directory, file), 'r') as f:
            read_data = f.read()
            new_f = open(os.path.join(root_directory, file), "w+")
            s = read_data.replace("![](wiki-attachment:", "![](https://github.com/michaelkm03/html2markdown/blob/master/markdown/AN/pages/attachments/")
            s = s.replace(regex,'modified')
            new_f.write(s)
            li.append(f.name)


print li