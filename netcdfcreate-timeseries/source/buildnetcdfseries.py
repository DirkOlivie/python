import numpy as np
import os
from netCDF4 import Dataset
import netCDF4 as nc
import math

import getspeciesinfo
import getcmip6expidinfo

import sys
sys.path.insert(0,'/nird/home/olivie/code/python/routines/source')
import daysince

#
def buildnetcdfseries(typevarlist, freqtype, data, calendar, time_units, version, overwrite):
#-----------------------
    '''
    REMARKS

    MODIFICATIONS

    AIM 

    INPUT
        typevarlist
        freqtype
        data           : structure containing
            timelist : decimal year
        calendar       : 'noleap'
        time_units     : 'days since 1850-01-01' or 'days since 0001-01-01'
 	    version        : string describing the version
        overwrite      : True or False

    CALLED BY
	    createnetcdfseries

    CALLS
        daysince [CURRENTLY NOT EXISTING]
    '''
#------------------------------------------------ 
#
    print('Doing expid : ', data[0]['expid'])
    print('Variable    : ', data[0]['variable'])
    print('Typevarlist : ', typevarlist)

    variable=data[0]['variable']
    expid=data[0]['expid']
#
    Sinfo = getspeciesinfo.getspeciesinfo(species=variable)
    Einfo = getcmip6expidinfo.getcmip6expidinfo(expid=expid)

    print('Sinfo : ', Sinfo)
    print('Einfo : ', Einfo)


#   I. TIME
#----------
#   time timeresolution
    if   ( freqtype == 'monthly' ) : nmonth=12
    elif ( freqtype == 'annual' or freqtype == 'YEA' or freqtype == 'MAR' or freqtype == 'SEP' ) : nmonth=1
    else :
        print('+++ buildnetcdfseries +++')
        print('No freqtype recognized : ', freqtype)
        quit()
#
    ntime=data[0]['ntime']
    print('ntime : ', ntime)

    yearlist  = np.zeros(ntime, dtype=int)
    monthlist = np.zeros(ntime, dtype=int)
    daylist   = np.zeros(ntime, dtype=int)
#
    for itime in range(ntime) :
        print(yearlist[itime])
        print(data[0]['timelist'][itime])    


#       year
        yearlist[itime] = math.floor(data[0]['timelist'][itime])
        
#       month
        if ( freqtype == 'monthly' ) :
            monthlist[itime] =  round(( ( data[0]['timelist'][itime] - float(math.floor(data[0]['timelist'][itime]))) + 1./24. ) * 12)
        elif ( freqtype == 'MAR' ) : 
            monthlist[itime] = 3
        elif ( freqtype == 'SEP' ) :  
            monthlist[itime] = 9
        elif ( freqtype == 'annual' or freqtype == 'YEA' ) :
            monthlist[itime] = 7
        else :
            print('+++ buildnetcdfseries +++')
            print('No freqtype recognized : ', freqtype)
            quit()

        if ( monthlist[itime] > 12 ) :
            print('+++ buildnetcdfseries +++')
            print(yearlist[itime], monthlist[itime])
            quit()
 
#       day
        daylist[itime] = 16

#   begin/start year wanted
    year0 = np.min(yearlist)
    year1 = np.max(yearlist)
#
#   new file
    cyear0=str("%4.4i"% year0)
    cyear1=str("%4.4i"% year1)
#
#   cperiod : in the name of the final file
    if ( year0 == year1 ) : cperiod=cyear0
    else                  : cperiod=cyear0+'01-'+cyear1+'12' 

#
#   III. OUTPUT FILE
#-------------------
#   outdir
    outdir='/scratch/olivie/code/python/netcdfcreate-timeseries/data/output/'+version
    if  not os.path.isdir(outdir) : os.makedirs(outdir)

    print('outdir : ', outdir)

#   output filename
#    filename=variable+'_'+expid+'_'+cperiod+'_'+freqtype+'_'+version+'.nc'
    filename=Sinfo['finalspecies']+'_'+freqtype+'_'+Einfo['model']+'_'+Einfo['scenario']+'_'+Einfo['identifier']+'_'+cperiod+'.nc'

    print('filename : ', filename)
#
#   IV. create new NetCDF file
#-----------------------------
    fn = outdir+'/'+filename
#
#   no overwriting
    if ( os.path.isfile(fn) and ( overwrite == False) ) : return

    print('File exists : ', os.path.isfile(fn))
    print('Overwrite : ', overwrite)
    print('Type : ', type(overwrite))

    ds = nc.Dataset(fn, 'w', format='NETCDF3_CLASSIC')

#   DIMENSIONS
    timedimid = ds.createDimension('time', None)                  # time dimension

#   VARIABLES
#   Define variables corresponding with dimensions
    timeid = ds.createVariable('time', 'f4', ('time',))              # time variable

#   Name of typevar
    typevaridlist=[]
    for typevar in typevarlist :
        typevaridlist.append(ds.createVariable('region_'+typevar,'f4', ('time'      ,)))

#   Date
    dateid    = ds.createVariable('date'   , 'i4', ('time',))  # integer

#   ATTRIBUTES
#   time 
    timeid.bounds        = "time_bnds"
    timeid.units         = time_units   # 2026-07-27
    timeid.calendar      = calendar     # 2026-07-27     
    timeid.axis          = "T"
    timeid.long_name     = "time"
    timeid.standard_name = "time"

#   typevar
    for itypevar in range(len(typevarlist)) :

        typevaridlist[itypevar].units = data[itypevar]['units']
        typevaridlist[itypevar].standard_name = Sinfo['standardname']

#   date
    dateid.long_name = 'current date as 8 digit integer (YYYYMMDD)'


#   V. WRITE FIELDS
#------------------
#   
#   LOOP OVER ALL GHGs
    for itypevar in range(len(typevarlist)) :
        typevaridlist[itypevar][:] = data[itypevar]['valuelist'][:]

#   DATE (YYYYMMDD) [whole series at once]
    for itime in range(ntime) : 
        dateid[itime]=yearlist[itime]*10000 + monthlist[itime]*100 + daylist[itime]

#   TIME (time daysince)
    if   ( time_units == 'days since 0000-01-01' ) : refdate=     101
    elif ( time_units == 'days since 1750-01-01' ) : refdate=17500101
    elif ( time_units == 'days since 1850-01-01' ) : refdate=18500101
    else : 
        print('+++ buildconcentration +++')
        print('No time_units recognized : ', time_units)
        quit()

    for itime in range(ntime) :
        timeid[itime] = daysince.daysince(refdate=refdate,enddate=yearlist[itime]*10000 + monthlist[itime]*100 + daylist[itime], calendar=calendar)
#        print('refdate : ', refdate)
#        print('enddate : ', yearlist[itime]*10000 + monthlist[itime]*100 + daylist[itime])
#        print('timeid[itime] : ', timeid[itime])

    ds.close()
