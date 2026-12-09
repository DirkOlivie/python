#! /bin/ksh
#
expidlist="NFSSP245norpddmsbc_tropstratchem_sdyn_01_f19_f19_cntr2019_h2emi_h2dep0p75_h2nhplus100tg_s01_hyway_20260403 \
           NFSSP245norpddmsbc_tropstratchem_sdyn_01_f19_f19_cntr2019_h2emi_h2dep0p75_h2shplus100tg_s01_hyway_20260403 \
           NFSSP245norpddmsbc_tropstratchem_sdyn_01_f19_f19_cntr2019_h2emi_h2dep0p75_h2shipplus100tg_s01_hyway_20260403 \
           NFSSP245norpddmsbc_tropstratchem_sdyn_01_f19_f19_cntr2019_h2emi_h2dep0p75_h2airplus100tg_s01_hyway_20260403"
#
varlist=" \
airmass \
c2h2 \
c2h4 \
c2h6 \
c3h6 \
c3h8 \
c6h6 \
ch3cho \
ch3coch3 \
ch3cooh \
ch3oh \
ch4 \
co \
dms \
drych3oh \
drych4 \
dryco \
dryh2 \
drych3coch3 \
drych3cooh \
drych3oh \
dryhcooh \
dryhcho \
drymhp \
dryo3 \
drypan \
emic2h2 \
emic2h4 \
emic2h6 \
emic3h6 \
emic3h8 \
emic6h6 \
emich3cho \
emich3coch3 \
emich3cooh \
emich3oh \
emico \
emidms \
emih2 \
emihcho \
emihcooh \
emiisop \
emimtp \
eminh3 \
eminox \
emiso2 \
emiso4 \
h2 \
h2o \
hcho \
hcooh \
hno3 \
isop \
lossch3cho \
lossch3coch3 \
lossch3cooh \
lossch3oh \
lossch4 \
losschocho \
lossco \
lossh2 \
lossh2o \
losshcho \
losshcooh \
lossisop \
losspan \
mhp \
mmroa \
mmrso4 \
mtp \
nh3 \
no2 \
no \
o3 \
oh \
pan \
toluene \
pfull \
phalf \
prodch3coch3 \
prodch3cooh \
prodch3oh \
prodco \
prodh2 \
prodh2o \
prodhcho \
prodhcooh \
prodmhp \
prodpan \
ps \
rlutcs \
rlut \
rsds \
rsdt \
rsutcs \
rsut \
so2 \
ta \
volume \
wetch3cho \
wetch3coch3 \
wetch3oh \
wethcho \
wethcooh \
wetmhp \
wetnh3 \
zg"
#
#varlist="emih2"
#
overwrite=False
version=v20250627
filenameformat=hyway
prodlossunits=hyway
freqfilelist="monthly"

#----------------------------------------------

listfile=ALL_noresm2_hyway.parallel

> ${listfile}

for var in ${varlist} ; do
    for expid in ${expidlist} ; do
        for freqfile in ${freqfilelist} ; do

          echo ${expid} ${var} ${overwrite}
          echo "python cmorize_wrapper.py ${expid} ${var} ${freqfile} ${version} ${filenameformat} ${prodlossunits} ${overwrite}" >> ${listfile}

        done
    done
done
