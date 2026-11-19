import sys
sys.path.insert(0,'/nird/home/olivie/code/python/cmip7-ghgconcentrations-input4mips/source')
import getemptydata

def removelastyearfromseries(S0):
#---------------------------
    '''
    INPUT
	    S0 : data structure
            with 'timestampe' : 'date' (integer) | 'year' (integer) | 'decimalyear' (float)

    RETURN 
        data structure

    CALLS
	    getemptydata (for the new final structure)

    '''
#-----------------------------
#
#   currently only implemented for timestamp = 'date' (YYYYMMDD)
    if ( S0['timestamp'] != 'date' ) :
        print('+++ removelastyearfromseries +++')
        print('timestamp : ', S0['timestamp'])
        quit()

    n0=S0['ntime']
#
#   check continuity
#   last date in first series
    yearlist = S0['timelist'] // 10000

    isubset = ( yearlist != yearlist[-1] )

    n1 = sum(isubset)
#
#   create new structure
    S=getemptydata.getemptydata(ntimemax=n1,nlatmax=S0['nlat'],timestamp=S0['timestamp'])

#
#   fill the structure
    S['valuelist'][0 :n1,:] = S0['valuelist'][0:n1,:]
    S['timelist' ][0 :n1  ] = S0['timelist' ][0:n1  ]

    S['name']   = S0['name']
    S['units']  = S0['units']
    S['ntime']  = n1


    S['timestamp'] = S0['timestamp']
    S['latitude']  = S0['latitude']
    S['nlat']      = S0['nlat'] 
    S['scenario']  = S0['scenario']
#
#   return
    return S
