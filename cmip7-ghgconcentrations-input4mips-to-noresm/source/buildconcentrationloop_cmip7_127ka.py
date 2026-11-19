import buildconcentrationloop2

'''
VARIABLES TO BE DEFINED
    version
    i4mpdownload
    specieslist        : variable name in final file
    overwrite          : True | False
    timeresolutionlist : 'monthly'
    periodlist         : 
    region             : 'GLOBAL' | 'ZONAL'            : original spatial resolution
    nlatlist           : 1 | 360                       : final spatial resolution    

CALLS
    buildconcentrationloop2

'''

if ( 1 == 1 ) :
#
#   overwrite    = False
    overwrite    = True
    version      = 'version20260727'
    specieslist  = ['CO2_LBC','CH4_LBC','N2O_LBC','CFCL3_LBC','CFC11eq_LBC','CF2CL2_LBC']
    nlatlist     = [360] # [360]       # [360] # final data
    time_units   = 'days since 1850-01-01'
    calendar     = 'noleap'
    timeresolutionlist = ['monthly'] ; regionlist = ['ZONAL']


    scenariolist     = ['CMIP-127ka'] ; i4mpdownloadlist = ['CR-CMIP-1-0-0'] ; periodlist = ['1850-1850']
#
    buildconcentrationloop2.buildconcentrationloop2(scenariolist=scenariolist, timeresolutionlist=timeresolutionlist, time_units=time_units, calendar=calendar, specieslist=specieslist, periodlist=periodlist, regionlist=regionlist, version=version, i4mpdownloadlist=i4mpdownloadlist, nlatlist=nlatlist, overwrite=overwrite)
