import buildnetcdfseries

import sys
sys.path.insert(0,'/nird/home/olivie/code/python/calcglob/source')
import readseries
import fillstatistics


def netcdfcreateseries(expid, variable, typevarlist, freqtype, calendar, time_units, version, overwrite) :
#---------------------
    '''
    INPUT


    CALLS

    '''
#   read all the data
    data = []
    for typevar in typevarlist :
        tmp=fillstatistics.fillstatistics(data=readseries.readseries(expid=expid, variable=variable, typevar=typevar, freqtype=freqtype), freqtype=freqtype)

        data.append(tmp)

#   write the netcdf file
    buildnetcdfseries.buildnetcdfseries(typevarlist=typevarlist, freqtype=freqtype, data=data, calendar=calendar, time_units=time_units, version=version, overwrite=overwrite)
