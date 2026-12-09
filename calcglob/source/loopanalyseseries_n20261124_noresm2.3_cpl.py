import loopanalyseseries2
import sys
sys.path.insert(0,'/nird/home/olivie/code/python/routines/source')
import cfiglayout

# MAIN PROGRAM

description='varcommon-typevarcommon'


# 1. N1850
#-----------------------
expidlist=[ \
           'N1850_f19_tn14_20190621ext', \
           'N1850frc2_f09_tn14_20191001ext', \
           'N1850_f19_tn14_20241127_test16', \
           'N1850_f19_tn14_noresm2_3_slf_output_20250529']
#
refidlist=expidlist
#
wlist=[1.,0.]
#
legendlist=[ \
            'NorESM2-LM (2x2)', \
            'NorESM2-MM (1x1)', \
            'NorESM2.3 - test16 (2x2)', \
            'NorESM2.3 - Astrid (2x2)']
#
smoothlist=[0,0,0,0]
colorlist=[0,1,2,3]
linestylelist=[0,0,0,0]
linewidthlist=[1,1,2,2]
#            
shiftlist=[-1599,-1199,-1599,-1599]
#
variablelist=['TREFHT','FSLNT','CLDTOT','SWCF','LWCF','PRECCPRECL','QREFHT','LHFLX', \
              'U10', \
              'tempocn','sssgaocn','sstgaocn','salngaocn', \
              'FSDS','FSDSC','SFDMS','EMI_DUST_TOT_noresm2', \
              'AOD_VISdivDAYFOC','U10','EMI_SALT_TOT_noresm2']  

#
code='n20261124_noresm2.3_cpl'
#
figlayout=cfiglayout.CFigLayout(legendlocation='')
#
typevarlist=['glob']
freqtypelist=['YEA']
#
# atmosphere
for freqtype in freqtypelist : 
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

# sea-ice
typevarlist=['NH','SH']
freqtypelist=['MAR','SEP']
variablelist=['ICEFRAC']
for freqtype in freqtypelist :
    loopanalyseseries2.loopanalyseseries2(expidlist=expidlist,refidlist=refidlist,wlist=wlist,legendlist=legendlist,shiftlist=shiftlist,smoothlist=smoothlist,variablelist=variablelist,typevarlist=typevarlist,freqtype=freqtype,description=description,code=code,figlayout=figlayout,colorlist=colorlist,linestylelist=linestylelist)


