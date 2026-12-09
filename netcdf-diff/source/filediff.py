import numpy as np

import sys
sys.path.insert(0,'/nird/home/olivie/code/python/routines/source')
import readvariablenamesnc
import readnc


def filediff(file0,file1) :
#-----------
    '''
    INPUT
        file0
        file1

    '''

#   variables in file0
    varlist = readvariablenamesnc.readvariablenamesnc(filename = file0)

#   loop over all variables
    for var in varlist :
#       read variable in file0
        field0=readnc.readnc(var, file0)
        field1=readnc.readnc(var, file1)
#       
        print('var : ', var, np.max(np.abs(field0-field1)))
