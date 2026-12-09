import buildozoneloop2


def main():
#---------------------------------
    '''
    CALLS
        buildozoneloop2

    REMARK

    VARIABLES TO DEFINE
        species : 'vmro3'
        version
        periodlist
        scenarionlist
        i4mpdownload
        dolon : True (have explicit longitudes) | False (use zonal mean)
        fromclim : '-clim' | ''

    '''

    species='vmro3' 
    dolon=True
#   version='version20260722' # used in NorESM3 for CMIP7
    version='version20261031' # to test reproducibility   


#   I. piControl climatology
#---------------------------
#   overwrite=False
    overwrite=True

    calendar='noleap' ; time_units='days since 1850-01-01'

    hybridperiod='1850-clim'
    hybridscenario='CMIP'
    hybridi4mpdownload='FZJ-CMIP-ozone-1-2'

    origindescriptionlist=[]

    yearlist=[1850]
    for year in yearlist :
        tmp = { 'year' : year, 'origyear': year, 'fromclim' : '-clim', 'i4mpdownload' : 'FZJ-CMIP-ozone-1-2', 'scenario' : 'CMIP'}
        origindescriptionlist.append(tmp)
#
#   buildozoneloop2
#    buildozoneloop2.buildozoneloop2(species=species, origindescriptionlist=origindescriptionlist, hybridperiod=hybridperiod, hybridscenario=hybridscenario, hybridi4mpdownload=hybridi4mpdownload,version=version, dolon=dolon, overwrite=overwrite, calendar=calendar, time_units=time_units)

#   II. historical
#-----------------
#   overwrite=False
    overwrite=True

    calendar='noleap' ; time_units='days since 1750-01-01'

    hybridperiod='1849-2022'
    hybridscenario='CMIP'
    hybridi4mpdownload='FZJ-CMIP-ozone-2-0'

    origindescriptionlist=[]

#   1849 (part 1)
    yearlist=[1849]
    for year in yearlist :
        tmp = { 'year' : year, 'origyear': 1850, 'fromclim' : '', 'i4mpdownload' : 'FZJ-CMIP-ozone-2-0', 'scenario' : 'CMIP'}
        origindescriptionlist.append(tmp)

#   1850-2022 (part 2)
    yearlist=list(range(1850,2022+1))
    for year in yearlist :
        tmp = { 'year' : year, 'origyear': year, 'fromclim' : '', 'i4mpdownload' : 'FZJ-CMIP-ozone-2-0', 'scenario' : 'CMIP'}
        origindescriptionlist.append(tmp)    

#   buildozoneloop2
#   buildozoneloop2.buildozoneloop2(species=species, origindescriptionlist=origindescriptionlist, hybridperiod=hybridperiod, hybridscenario=hybridscenario, hybridi4mpdownload=hybridi4mpdownload,version=version, dolon=dolon, overwrite=overwrite, calendar=calendar, time_units=time_units)
#
#   III. scenario
#----------------
#   overwrite=False
    overwrite=True

    calendar='noleap' ; time_units='days since 1750-01-01'

    scenariolist=['h','hl','l','ln','m','ml','vl']
#   scenariolist=['h','hl','l'     ,'m'     ,'vl']
#   scenariolist=[             'ln',    'ml'     ]

#   loop over all scenearios
    for scenario in scenariolist :

#       hybridperiod='2021-2101'
        hybridperiod='2021-2501'
        hybridscenario='ScenarioMIP'
        hybridi4mpdownload='FZJ-CMIP-ozone-'+scenario+'-1-0'

        origindescriptionlist=[]

#       2021 (part 1) : taken from historical
        yearlist=[2021]
        for year in yearlist :
            tmp = { 'year' : year, 'origyear': year, 'fromclim' : '', 'i4mpdownload' : 'FZJ-CMIP-ozone-2-0', 'scenario' : 'CMIP'}
            origindescriptionlist.append(tmp)

#       2022-2100 (part 2)
        yearlist=list(range(2022,2100+1))
        for year in yearlist :
            tmp = { 'year' : year, 'origyear': year, 'fromclim' : '', 'i4mpdownload' : 'FZJ-CMIP-ozone-'+scenario+'-1-0', 'scenario' : 'ScenarioMIP'}
            origindescriptionlist.append(tmp)

#       2100 (part 3)
        yearlist=[2200,2300,2400,2500,2501]
#        yearlist=[2101]
        for year in yearlist :
            tmp = { 'year' : year, 'origyear': 2100, 'fromclim' : '', 'i4mpdownload' : 'FZJ-CMIP-ozone-'+scenario+'-1-0', 'scenario' : 'ScenarioMIP'}
            origindescriptionlist.append(tmp)

        print(origindescriptionlist)

#       buildozoneloop2
        buildozoneloop2.buildozoneloop2(species=species, origindescriptionlist=origindescriptionlist, hybridperiod=hybridperiod, hybridscenario=hybridscenario, hybridi4mpdownload=hybridi4mpdownload,version=version, dolon=dolon, overwrite=overwrite, calendar=calendar, time_units=time_units)
#
if __name__ == '__main__':
    main()
