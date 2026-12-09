import netcdfcreateseriesloop2

# GLOBAL MEAN : f09 and f19 together
#-----------------------------------
#
#overwrite=False
overwrite=True

expidlist=[ \
            'NHIST_f19_tn14_20190625ext', \
            'NHIST_02_f19_tn14_20190801ext', \
            'NHIST_03_f19_tn14_20190801ext', \
            \
            'NHISTfrc2_f09_tn14_20191001ext', \
            'NHISTfrc2_02_f09_tn14_20200427ext', \
            'NHISTfrc2_03_f09_tn14_20200519ext', \
            \
            'NSSP126frc2_f19_tn14_20191014', \
            'NSSP245frc2_f19_tn14_20191014', \
            'NSSP245frc2_02_f19_tn14_20191014', \
            'NSSP245frc2_03_f19_tn14_20191014', \
            'NSSP370frc2_f19_tn14_20191014', \
            'NSSP370frc2_02_f19_tn14_20191118', \
            'NSSP370frc2_03_f19_tn14_20191118', \
            'NSSP585frc2_f19_tn14_20191014', \
            \
            'NSSP126frc2_f09_tn14_20191105', \
            'NSSP245frc2_f09_tn14_20191105', \
            'NSSP370frc2_f09_tn14_20191105', \
            'NSSP585frc2_f09_tn14_20191105']
#
variablelist=[\
              'ICEFRAC_as_fraction']
typevarlist=['NH','73N90N7W49E','73N90N7W49ESEA','60N90NSEA']
#freqtypelist=['YEA','SEP','MAR','monthly']
freqtypelist=['monthly']
#
calendar='noleap'
time_units='days since 1850-01-01'

version='v20261126_noresm2_erik'
#
#
netcdfcreateseriesloop2.netcdfcreateseriesloop2(expidlist=expidlist, variablelist=variablelist, typevarlist=typevarlist, freqtypelist=freqtypelist, calendar=calendar, time_units=time_units, version=version, overwrite=overwrite)
