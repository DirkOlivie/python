'''
NAME


PURPOSE

MODIFICATIONS
    (2026-11-24) : additional arguments



'''

import cmorize
import sys


expid         = sys.argv[1]
var           = sys.argv[2]
freqfile      = sys.argv[3]
version       = sys.argv[4]
filenameformat= sys.argv[5]
prodlossunits = sys.argv[6]
overwrite     = sys.argv[7]

# overwrite is interpreted as string during argument reading
# should be converted to 
if ( overwrite == 'True' ) :
    overwrite=True
elif ( overwrite == 'False' ) :
    overwrite=False
else :
    print('No overwrite recognized : ', overwrite)
    quit()

print(expid)
print(var)

cmorize.cmorize(expid=expid, var=var, freqfile=freqfile, version=version, filenameformat=filenameformat, prodlossunits=prodlossunits, overwrite=overwrite) 
