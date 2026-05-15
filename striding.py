Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a="data science"
a[::]
'data science'
a[::2]
'dt cec'
a=[::1]
SyntaxError: invalid syntax
a[::1]
'data science'
a="Machine Learning"
[::3]
SyntaxError: invalid syntax
a[::3]
'Mheeng'
a[::5]
'Mnag'
a[3:11]
'hine Lea'
a[:7]
'Machine'
a[9:]
'earning'
a[::6]
'Men'
a="cloud computing"
a[1:9:2]
'lu o'
a[1:10:3]
'ldo'
a[2:14:4]
'ocu'
a[3:13]
'ud computi'
a[2:14]
'oud computin'
a[3:13:5]
'um'
a[3:9:1]
'ud com'
a[5:14:2]
' optn'
a[1:8:3]
'ldo'
a[0:14:6]
'cci'
>>> a="python course"
>>> a[-1:-6:-2]
'ero'
>>> a[-2:-12:-4]
'sch'
>>> a[-3:13:-2]
''
>>> a[-3:-13:-2]
'ro ot'
>>> a[-4:-10:-5]
'uo'
>>> a[-1:-9:-3]
'eu '
>>> a[3:8:2]
'hnc'
>>> a[9:4:3]
''
>>> a[-6:-4:-2]
''
>>> a[::1]
'python course'
>>> a[::-1]
'esruoc nohtyp'
>>> a[::-6]
'e p'
