import removelastyearfromseries

import sys
sys.path.insert(0,'/nird/home/olivie/code/python/cmip7-ghgconcentrations-input4mips/source')
import getemptydata

def glueseries(S0, S1, remove_overlap=False):
#-------------
    '''
    INPUT
	    S0 : data structure
        S2 : data structure

    RETURN 
        data structure

    CALLS
	    getemptydata (for the new final structure)

    MODIFICATIONS :
        


    '''
#-----------------------------
#
    print('+++ glueseries +++')
    print('n0 : ', S0['ntime'])
    print('n1 : ', S1['ntime'])

# 	check units and variable and latitudes : should be the same
    if ( S0['units'] != S1['units'] \
      or S0['name' ] != S1['name' ] \
      or S0['nlat' ] != S1['nlat' ]) :
        print('+++ glueseries +++')
        print('Different names or units : ', S0['unit'], S1['unit'], S0['name'], S1['name'])
        quit()
#
    n0=S0['ntime']
    n1=S1['ntime']
#
#   check both have timestamp = 'date'
    if ( S0['timestamp'] != 'date' \
      or S1['timestamp'] != 'date' ) :
        print('+++ glueseries +++')
        print('Current implementation only works for timestamp = date')
        print('timestamp S0 : ', S0['timestamp'])
        print('timestamp S1 : ', S1['timestamp'])
        quit()
#
#   check continuity
#   last date in first series
    year0 = S0['timelist'][-1] // 10000 # last element , integer division
#   first date in last series
    year1 = S1['timelist'][0] // 10000     # integer division

#   compare years
    if ( ( year0 + 1 ) == year1 ) :                                       # everything fine - consecutive years 
        print('ok')
    elif ( ( year0 >= year1 ) and ( remove_overlap == True ) ) :          
        while (year0 >= year1) :
            S0 = removelastyearfromseries.removelastyearfromseries(S0=S0)
            year0 = S0['timelist'][-1] // 10000
            n0    = S0['ntime']
    elif ( ( ( year0 + 1 ) != year1 ) and ( remove_overlap == False ) ) : # 
        print('+++ glueseries +++')
        print('Data sets do not glue together : ', year0, year1)
        quit()
    else :
        print('+++ glueseries +++')
        print('Not recognized ...')
        quit()

#   compare months and days 
    mmdd0 = S0['timelist'][-1] % 10000 # modulo
    mmdd1 = S1['timelist'][0]  % 10000 # modulo

#   compare months+days : both should be the same (monthly)
    if ( mmdd0 == 1216 and mmdd1 == 116 ) : # monthly data
        print('ok')    
    elif ( mmdd0 == 701 and mmdd1 == 701 ) : # daily data
        print('ok')
    else :
        print('+++ glueseries +++')
        print('Two timeseries do not match nicely')
        print('First series (last date)   : ', S0['timelist'][-1])
        print('Second series (frist date) : ', S1['timelist'][0])
        quit()
#
#   create new structure
    S=getemptydata.getemptydata(ntimemax=n0+n1,nlatmax=S0['nlat'],timestamp=S0['timestamp'])

#
#   fill the structure
    print(n0,n1)

    S['valuelist'][0 :n0   ,:] = S0['valuelist']
    S['valuelist'][n0:n0+n1,:] = S1['valuelist']

    S['timelist'][0 :n0   ] = S0['timelist']
    S['timelist'][n0:n0+n1] = S1['timelist']

    S['name']   = S0['name']
    S['units']  = S0['units']
    S['ntime']  = n0+n1


    S['timestamp'] = S0['timestamp']
    S['latitude']  = S0['latitude']
    S['nlat']      = S0['nlat'] 
    S['scenario']  = S0['scenario']+'_'+S1['scenario']
#
#   return
    return S
