import loopanalyseseries2
import sys
sys.path.insert(0,'/nird/home/olivie/code/python/routines/source')
import cfiglayout


figlayout=cfiglayout.CFigLayout(xrange=[1750,2025])


# 2. NORESM2.5 and NORESM2-MM (CMIP6) and cesm3
#------------------------------------------------------------------------
#
expidlist=[ \
           'N1850frc2_f09_tn14_20191001ext', \
           'N1850_f19_tn14_20190621ext', \
            \
           'n1850esmGHGGaxg.LM.nor30b27.001.20261016', \
           'n1850esmGHGGaxg.LM.nor30b27.003.20261024', \
           'n1850esmGHGGaxg.LM.nor30b29a.024.20261116', \
            \
           'n1850GHGGaxg.LM.nor30b27.002.20261016', \
           'n1850GHGGaxg.LM.nor30b28.011.20261102', \
           'n1850GHGGaxg.LM.nor30b29.017.20261109', \
            \
           'nHistEsmGHGGaxg.LM.nor30b28.008.20261029', \
           'nHistEsmGHGGaxg.LM.nor30b29a.r2i1p1f1.022.20261118', \
           'nHistEsmGHGGaxg.LM.nor30b29a.r3i1p1f1.023.20261113', \

           'nHistGHGGaxg.LM.nor30b28.r1i1p1f1.010.20261030ext', \
           'NHistGhgGaxg.LM.nor30b29a.r2i1p1f1.020.20261113', \
           'NHistGhgGaxg.LM.nor30b29a.r3i1p1f1.021.20261113' \
          ]
#
legendlist=['NorESM2-MM', \
            'NorESM2-LM', \
             \
            'b27/b29 (n1850esm)', \
            '', \
            '', \
             \
            'b27/b28/b29 (n1850)', \
            '', \
            '', \
             \
            'b28/b29 (nhistesm)', \
            '', \
            '', \
             \
            'b28/b29 (nhist)', \
            '', \
            '' \
           ] 

   
#
refidlist=expidlist # become 1 object
#
wlist=[1.,0.]
#
smoothlist    = [0,0,         0,0,0,          0,0,0,          0,0,0, 0,0,0]
shiftlist     = [550,150,     1750,1750,1750, 1750,1750,1750, 0,0,0, 0,0,0]
colorlist     = [4,5,         2,2,2,          3,3,3,          0,0,0, 1,1,1]
linestylelist = [2,2,         0,0,0,          0,0,0,          0,0,0, 0,0,0]
linewidthlist = [1,1,         2,2,2,          2,2,2,          2,2,2, 2,2,2]

#
# tempocn
description='typevarcommon-varcommon'
variablelist=[\
#              'SFDST_A2','SFDST_A3', \
#              'DF_SO2', 'DF_H2O2', 'DF_H2SO4' : only DF_SO2 in new output
              'FSDS','FSDSC', \
#              'PRECC','PRECL', \  # PRECL not in new output
#              'PRECT'
              'TREFHT','QREFHT','LHFLX','FSLNT','SWCF','LWCF','CLDTOT', \
#              'SFDMS','EMI_DUST_TOT_noresm2','EMI_SALT_TOT_noresm2','SFisoprene','SFmonoterp',
              'U10', \
              'tempocn','sssgaocn','sstgaocn','salngaocn']
#              'cb_DMS','cb_BC','cb_OM','cb_SULFATE','cb_DUST','cb_SALT' : not in new output
typevarlist=['glob']
freqtype='YEA'
#
code='n20261112_noresm2.5_cmip7_hist'
#
loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist,linewidthlist=linewidthlist)

# AMOC
freqtype='YEA'
typevarlist=['glob','atlarc']
variablelist=['mmflxdmax26.0Nocn']
loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist,linewidthlist=linewidthlist)

# DRAKE PASSAGE
freqtype='YEA'
typevarlist=['drake_passage']
variablelist=['voltrocn']
loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist,linewidthlist=linewidthlist)

# AOD : AODVIS is missing !!
nexpid=len(expidlist)
description='typevarcommon'
freqtype='YEA'
typevarlist=['glob']
variablegrouplist=[\
#                   ['AOD_VISdivDAYFOC']*2+['AODVISdivDAYFOC']*(nexpid-2)
                   ['PRECCPRECL'          ]*2+['PRECCPRECL']*(nexpid-2), \
                   ['SFDMS'               ]*2+['emis_DMS'  ]*(nexpid-2), \
                   ['EMI_DUST_TOT_noresm2']*2+['emis_DUST' ]*(nexpid-2), \
                   ['EMI_SALT_TOT_noresm2']*2+['emis_SALT' ]*(nexpid-2) \
#                   ['SFisoprene']*(nexpid-9)+['emis_isoprene']*9, \
#                   ['SFmonoterp']*(nexpid-9)+['emis_monoterp']*9 \
                  ]
for variablelist in variablegrouplist :
    loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist,linewidthlist=linewidthlist)



# REMOVE LAST 2 eleemnts
#del expidlist[    -9:-7]
#del legendlist[   -9:-7]
#del shiftlist[    -9:-7]
#del smoothlist[   -9:-7]
#del linestylelist[-9:-7]
#del linewidthlist[-9:-7]
#del colorlist[    -9:-7]


# REMOVE LAST element
#del expidlist[    -8]
#del legendlist[   -8]
#del shiftlist[    -8]
#del smoothlist[   -8]
#del linestylelist[-8]
#del linewidthlist[-8]
#del colorlist[    -8]

description='typevarcommon-varcommon'

# ICE
freqtype='SEP'
typevarlist=['NH','SH']
variablelist=['ICEFRAC']
loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist,linewidthlist=linewidthlist)


freqtype='MAR'
typevarlist=['NH','SH']
variablelist=['ICEFRAC']
loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist,linewidthlist=linewidthlist)
