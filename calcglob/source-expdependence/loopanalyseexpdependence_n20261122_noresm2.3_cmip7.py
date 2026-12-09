import loopanalyseexpdependence2
import sys
sys.path.insert(0,'/nird/home/olivie/code/python/routines/source')
import cfiglayout


generaldescription='varcommon-typevarcommon'
generalcode='n20261122_noresm2.3_cmip7'

figlayout=cfiglayout.CFigLayout()


listA=[ \
       'NF1850norbc_tropstratchem_f19_f19_t02_20260829', \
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
       'NF1850norbc_2023climo_tropstratchem_f19_f19_t02_20260829', \
\
       'NF1850norbc_2022scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-h_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-h_tropstratchem_f19_f19_t02_20260829', \
\
       'NF1850norbc_2022scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2025scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2030scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2040scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2050scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2060scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2070scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2080scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2090scen-vl_tropstratchem_f19_f19_t02_20260829', \
       'NF1850norbc_2100scen-vl_tropstratchem_f19_f19_t02_20260829' ]
#
nexpid=len(listA)

expyear0list=[21]*nexpid # begin year
expyear1list=[30]*nexpid # end year
refyear0list=expyear0list # begin year
refyear1list=expyear1list # end year
seasonlist=['YEA']*nexpid
xvaluelist=[1850,1860,1870,1880,1890,1900,1910,1920,1930,1940,1950,1960,1970,1980,1990,2000,2010,2020,2023, \
            2022,2025,2030,2040,2050,2060,2070,2080,2090,2100, \
            2022,2025,2030,2040,2050,2060,2070,2080,2090,2100]
xtitle='Time'
xunits='year'


# 2. ABSOLUTE VALUES
#----------------------------------
# x-axis
expidlist=listA
refidlist=expidlist
wlist=[1.,0.]
#
# variables
varlist=['CH4_SRF']
typevarlist=['glob']
legendlist=['']
colorlist=[0]
linestylelist=[0]
description=generaldescription
#
code=generalcode
#
loopanalyseexpdependence2.loopanalyseexpdependence2(\
        expidlist=expidlist,refidlist=refidlist, \
        expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
        wlist=wlist, \
        varlist=varlist,typevarlist=typevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
        xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
        description=description,code=code,figlayout=figlayout)

