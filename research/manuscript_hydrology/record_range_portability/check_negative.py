"""Name-boundary unit checks; no untrusted extraction."""
from zipfile import ZipInfo
from verify_zip import audit_names

cases=[('../file',),('C:/absolute',),('safe/COM1.txt',),('safe/LPT².csv',),('safe/bad. ',),
       ('alpha/Report.pdf','ALPHA/data.xlsx'),('base/café.txt','base/cafe\u0301.txt'),
       ('a','a/b'),('same','same'),('/abs',),('back\\slash',),('stream:file',),
       ('ok/'+'a'*256,),('dot/./file',)]
for names in cases:
    try:
        audit_names([ZipInfo(n) for n in names])
    except ValueError:
        continue
    raise AssertionError(names)
assert audit_names([ZipInfo('safe/Report.docx'),ZipInfo('safe/deep/a.html')])
print(len(cases),'malformed name cases rejected; relative safe control passed.')
