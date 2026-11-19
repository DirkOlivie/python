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
    version      = 'version20261103'
    specieslist  = ['CO2_LBC','CH4_LBC','N2O_LBC','CFCL3_LBC','CFC11eq_LBC','CF2CL2_LBC']
    nlatlist     = [360] # [360]       # [360] # final data
    time_units   = 'days since 1750-01-01'
    calendar     = 'noleap'
    timeresolutionlist = ['monthly'] ; regionlist = ['ZONAL']


#   historical
#    scenariolist     = ['CMIP'] ; i4mpdownloadlist = ['CR-CMIP-1-0-0'] ; periodlist = ['1750-2022']
#   historical+scenario
    scenariolist     = ['CMIP_ScenarioMIP_ScenarioMIP'] ; i4mpdownloadlist = ['CR-CMIP-1-0-0_CR-h-1-1-0_CR-h-ext-1-1-0', \
                                                                              'CR-CMIP-1-0-0_CR-hl-1-1-0_CR-hl-ext-1-1-0', \
                                                                              'CR-CMIP-1-0-0_CR-l-1-1-0_CR-l-ext-1-1-0', \
                                                                              'CR-CMIP-1-0-0_CR-ln-1-1-0_CR-ln-ext-1-1-0', \
                                                                              'CR-CMIP-1-0-0_CR-m-1-1-0_CR-m-ext-1-1-0', \
                                                                              'CR-CMIP-1-0-0_CR-ml-1-1-0_CR-ml-ext-1-1-0', \
                                                                              'CR-CMIP-1-0-0_CR-vl-1-1-0_CR-vl-ext-1-1-0', ] 
    periodlist = ['1750-2500']
#
    buildconcentrationloop2.buildconcentrationloop2(scenariolist=scenariolist, timeresolutionlist=timeresolutionlist, time_units=time_units, calendar=calendar, specieslist=specieslist, periodlist=periodlist, regionlist=regionlist, version=version, i4mpdownloadlist=i4mpdownloadlist, nlatlist=nlatlist, overwrite=overwrite)
