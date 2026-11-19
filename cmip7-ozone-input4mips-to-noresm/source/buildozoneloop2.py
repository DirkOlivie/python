import numpy as np

import buildozone

def buildozoneloop2(species, origindescriptionlist, hybridperiod, hybridscenario, hybridi4mpdownload, version, dolon, overwrite, calendar, time_units):
#------------------
    '''
    INPUT
        species : 'vmro3'
        periodlist : 
        version  
        scenariolist
        i4mpdownload
        fromclim
        dolon
        overwrite
        calendar
        time_units

    CALLED BY
        buildozoneloop

    CALLS
        buildozone

    '''

    #

    buildozone.buildozone(species=species, origindescriptionlist=origindescriptionlist, hybridperiod=hybridperiod, hybridscenario=hybridscenario, hybridi4mpdownload=hybridi4mpdownload, version=version, dolon=dolon, overwrite=overwrite, calendar=calendar, time_units=time_units)
