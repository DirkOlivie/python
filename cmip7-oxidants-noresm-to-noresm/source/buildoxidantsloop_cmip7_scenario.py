import buildoxidantsloop2


def main():
#---------------------------------
    '''
    CALLS
        buildoxidantsloop2

    REMARK :

    '''

#   III. scenario
#---------------------------
    version='version20261021'

#   1. oxidants
    time_units='days since 1750-01-01'
    calendar='noleap'

    bctype='oxidants' ; specieslist=['O3','OH','NO3','HO2','HALONS']

#   overwrite=False
    overwrite=True
        
    scenariolist=['h']
#   scenariolist=['vl']
#   scenariolist=['m']
#   scenariolist=['l']
#   scenariolist=['hl']
#   scenariolist=['ml']
#   scenariolist=['ln']

    for scenario in scenariolist :

        expiddescriptionlist = [ \
#                             { 'year' : 2021, 'expid' : 'NF1850norbc_2022scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2022, 'expid' : 'NF1850norbc_2022scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2025, 'expid' : 'NF1850norbc_2025scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2030, 'expid' : 'NF1850norbc_2030scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2040, 'expid' : 'NF1850norbc_2040scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2050, 'expid' : 'NF1850norbc_2050scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2060, 'expid' : 'NF1850norbc_2060scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2070, 'expid' : 'NF1850norbc_2070scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2080, 'expid' : 'NF1850norbc_2080scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2090, 'expid' : 'NF1850norbc_2090scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2100, 'expid' : 'NF1850norbc_2100scen-'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
#                             { 'year' : 2101, 'expid' : 'NF1850norbc_2100'+scenario+'_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'}
                             { 'year' : 2120, 'expid' : 'NF1850norbc_2120scen-'+scenario+'-ext_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
                             { 'year' : 2150, 'expid' : 'NF1850norbc_2150scen-'+scenario+'-ext_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
                             { 'year' : 2200, 'expid' : 'NF1850norbc_2200scen-'+scenario+'-ext_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
                             { 'year' : 2300, 'expid' : 'NF1850norbc_2300scen-'+scenario+'-ext_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
                             { 'year' : 2500, 'expid' : 'NF1850norbc_2500scen-'+scenario+'-ext_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'} , \
                             { 'year' : 2501, 'expid' : 'NF1850norbc_2501scen-'+scenario+'-ext_tropstratchem_f19_f19_t02_20260829'          , 'period' : '0021-0030'}   \
                           ]
#
        buildoxidantsloop2.buildoxidantsloop2(bctype=bctype, specieslist=specieslist, expiddescriptionlist=expiddescriptionlist, scenario='scen-'+scenario, time_units=time_units, calendar=calendar, version=version, overwrite=overwrite)


if __name__ == '__main__':
    main()
