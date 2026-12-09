import loopanalyseexpdependencesinglevar2
import sys
sys.path.insert(0,'/nird/home/olivie/code/python/routines/source')
import cfiglayout


generaldescription='varcommon-typevarcommon'
generalcode='n20261129_noresm2.3_cmip7'

figlayout=cfiglayout.CFigLayout()


expidlist=[ \
       ['NF1850norbc_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1860climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1870climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1880climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1890climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1900climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1910climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1920climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1930climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1940climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1950climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1960climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1970climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1980climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_1990climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2000climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2010climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2020climo_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2023climo_tropstratchem_f19_f19_t02_20260829'],  \
\
       ['NF1850norbc_2022scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-h_tropstratchem_f19_f19_t02_20260829'], \
\
       ['NF1850norbc_2022scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-vl_tropstratchem_f19_f19_t02_20260829'], \
\
       ['NF1850norbc_2022scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-m_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-m_tropstratchem_f19_f19_t02_20260829'], \
\
       ['NF1850norbc_2022scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-l_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-l_tropstratchem_f19_f19_t02_20260829'], \
\
       ['NF1850norbc_2022scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-hl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-hl_tropstratchem_f19_f19_t02_20260829'], \
\
       ['NF1850norbc_2022scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-ml_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-ml_tropstratchem_f19_f19_t02_20260829'], \
\
       ['NF1850norbc_2022scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-ln_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-ln_tropstratchem_f19_f19_t02_20260829'] \
]
#
nexpid=len(expidlist)

expyear0list=[[21]*19,[21]*10,[21]*10,[21]*10,[21]*10,[21]*10,[21]*10,[21]*10] # begin year
expyear1list=[[30]*19,[30]*10,[30]*10,[30]*10,[30]*10,[30]*10,[30]*10,[30]*10] # end year
refyear0list=expyear0list # begin year
refyear1list=expyear1list # end year
seasonlist=['YEA','YEA','YEA','YEA','YEA','YEA','YEA','YEA']
xvaluelist=[ \
            [1850,1860,1870,1880,1890,1900,1910,1920,1930,1940,1950,1960,1970,1980,1990,2000,2010,2020,2023], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100], \
            [2022,2025,2030,2040,2050,2060,2070,2080,2090,2100]  \
           ]
xtitle='Time'
xunits='year'

refidlist=expidlist
wlist=[1.,0.]
#
# variables
varlist       = ['CH4_SRF','N2O_SRF','CO2_SRF','EMI_BC_TOT_noresm2','EMI_SO2_TOT_noresm2', \
                 'OH_SRF','HO2_SRF','O3_SRF','NO3_SRF']
typevarlist   = ['glob']
legendlist    = ['historical','scenario-h','scenario-vl','scenario-m','scenario-l','scenario-hl','scenario-ml','scenario-ln']
colorlist     = [0,1,2,3,4,5,6,7]
linestylelist = [0,0,0,0,0,0,0,0]
description=generaldescription
#
code=generalcode
#
loopanalyseexpdependencesinglevar2.loopanalyseexpdependencesinglevar2(\
        expidlist=expidlist,refidlist=refidlist, \
        expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
        wlist=wlist, \
        varlist=varlist,typevarlist=typevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
        xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
        description=description,code=code,figlayout=figlayout)
#
# DIFFERENCE : FSLNT
refidlist = [ ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*19, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10, \
              ['NF1850norbc_tropstratchem_f19_f19_t02_20260829']*10]
wlist=[1.,-1.]              
varlist=['FSLNT']
loopanalyseexpdependencesinglevar2.loopanalyseexpdependencesinglevar2(\
        expidlist=expidlist,refidlist=refidlist, \
        expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
        wlist=wlist, \
        varlist=varlist,typevarlist=typevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
        xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
        description=description,code=code,figlayout=figlayout)



