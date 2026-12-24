def item(**data):
    for k,v in data.items():
        print(k,v)


data={'name':'shahroz','age':'20','working':'alnafi'}
newdata={'name':'shahroz','age':'22'}
c=data+newdata
item(**c)