import netcdfcreateseries

def netcdfcreateseriesloop2(expidlist, variablelist, typevarlist, freqtypelist, calendar, time_units, version, overwrite) :
#--------------------------
    '''


    '''
    for expid in expidlist :
        for variable in variablelist :
            for freqtype in freqtypelist :

                netcdfcreateseries.netcdfcreateseries(expid=expid, variable=variable, typevarlist=typevarlist, freqtype=freqtype, calendar=calendar, time_units=time_units, version=version, overwrite=overwrite)
